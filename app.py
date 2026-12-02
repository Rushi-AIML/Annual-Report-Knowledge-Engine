
import os

from flask import Flask, render_template, request, jsonify
from werkzeug.utils import secure_filename

from config import Config

from services.pdf_extractor import extract_pdf_text
from services.table_extractor import extract_pdf_tables
from services.text_cleaner import clean_text
from services.chunking import create_chunks
from services.embeddings import EmbeddingService
from services.vector_database import VectorDatabase
from services.query_engine import QueryEngine


app = Flask(__name__)
app.config.from_object(Config)

# Create required directories
for folder in [
    Config.UPLOAD_FOLDER,
    Config.EXTRACTED_FOLDER,
    Config.VECTOR_STORE_FOLDER,
    Config.LOG_FOLDER
]:
    os.makedirs(folder, exist_ok=True)

ALLOWED_EXTENSIONS = {"pdf"}

query_engine = None
uploaded_report = False


def allowed_file(filename):
    return (
        "." in filename
        and filename.rsplit(".", 1)[1].lower() in ALLOWED_EXTENSIONS
    )


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/api/upload", methods=["POST"])
def upload_pdf():

    global query_engine, uploaded_report

    if "file" not in request.files:
        return jsonify({"error": "No PDF file provided"}), 400

    file = request.files["file"]

    if not file.filename:
        return jsonify({"error": "Please select a PDF file"}), 400

    if not allowed_file(file.filename):
        return jsonify({"error": "Only PDF files are allowed"}), 400

    filename = secure_filename(file.filename)

    pdf_path = os.path.join(
        Config.UPLOAD_FOLDER,
        filename
    )

    try:
        file.save(pdf_path)

        # Extract PDF text page-wise
        pages = extract_pdf_text(pdf_path)

        # Extract financial tables
        tables = extract_pdf_tables(pdf_path)

        # Clean extracted page text
        for page in pages:
            page["content"] = clean_text(page["content"])

        # Create text and table chunks
        chunks = create_chunks(
            extracted_pages=pages,
            extracted_tables=tables
        )

        if not chunks:
            return jsonify({
                "error": "No readable content found in the PDF"
            }), 400

        # Generate local embeddings
        embedding_service = EmbeddingService()

        texts = [
            chunk["content"]
            for chunk in chunks
        ]

        embeddings = embedding_service.generate_embeddings(texts)

        # Store chunks in ChromaDB
        vector_database = VectorDatabase()
        vector_database.reset()

        stored_count = vector_database.add_chunks(
            chunks,
            embeddings
        )

        # Reinitialize Q&A engine after database reset
        query_engine = None
        uploaded_report = True

        return jsonify({
            "message": "PDF uploaded and processed successfully",
            "filename": filename,
            "pages_extracted": len(pages),
            "tables_extracted": len(tables),
            "evidence_records": stored_count
        })

    except Exception as error:
        app.logger.exception("PDF processing failed")

        uploaded_report = False

        return jsonify({
            "error": str(error)
        }), 500


@app.route("/api/ask", methods=["POST"])
def ask_question():

    global query_engine

    data = request.get_json(silent=True) or {}

    question = data.get("question", "").strip()

    if not question:
        return jsonify({"error": "Please enter a question"}), 400

    if not uploaded_report:
        return jsonify({
            "error": "Please upload an annual report first"
        }), 400

    try:
        if query_engine is None:
            query_engine = QueryEngine()

        result = query_engine.ask_question(question)

        return jsonify(result)

    except Exception:
        app.logger.exception("Question processing failed")

        return jsonify({
            "error": "Unable to process your question. Please try again."
        }), 500


if __name__ == "__main__":

    print("Starting Annual Report Knowledge Engine...")

    app.run(
        host="127.0.0.1",
        port=5000,
        debug=False
    )
