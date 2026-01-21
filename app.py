import gradio as gr
from modules.paper_search import search_papers
from modules.pdf_downloader import download_papers
from modules.text_extractor import extract_text
from modules.analyzer import analyze_papers
from modules.draft_generator import generate_draft
from modules.reviewer import review_draft
from utils.helpers import save_output

def run_system(topic):
    papers = search_papers(topic)
    pdfs = download_papers(papers)
    texts = extract_text(pdfs)
    analysis = analyze_papers(texts)
    draft = generate_draft(analysis)
    review = review_draft(draft)
    file_path = save_output(draft)

    return draft["Abstract"], draft["Methods"], draft["Results"], "\n".join(review), file_path

iface = gr.Interface(
    fn=run_system,
    inputs=gr.Textbox(label="Research Topic"),
    outputs=[
        gr.Textbox(label="Abstract"),
        gr.Textbox(label="Methods Comparison"),
        gr.Textbox(label="Results Synthesis"),
        gr.Textbox(label="Review Suggestions"),
        gr.File(label="Final Draft")
    ],
    title="AI System to Automatically Review and Summarize Research Papers"
)

if __name__ == "__main__":
    iface.launch()
