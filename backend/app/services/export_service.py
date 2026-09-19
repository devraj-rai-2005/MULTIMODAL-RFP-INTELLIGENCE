import os
import sys

# On Windows, register Conda's native DLL folder for WeasyPrint/Pango/Fontconfig
if sys.platform == "win32":
    conda_prefix = os.environ.get("CONDA_PREFIX", r"C:\Users\PC\.conda\envs\dev")
    dll_dir = os.path.join(conda_prefix, "Library", "bin")
    if os.path.exists(dll_dir):
        os.add_dll_directory(dll_dir)

from weasyprint import HTML



import os
from docx import Document as DocxDocument
from docx.shared import Inches, Pt, RGBColor
from weasyprint import HTML
from app.core.config import settings


class ExportService:
    @staticmethod
    def generate_docx(markdown_text: str, filename_prefix: str) -> str:
        doc = DocxDocument()

        # Styles
        style_normal = doc.styles["Normal"]
        style_normal.font.name = "Calibri"
        style_normal.font.size = Pt(11)

        lines = markdown_text.split("\n")
        in_table = False
        table_rows = []

        for line in lines:
            line_str = line.strip()
            if not line_str:
                continue

            if line_str.startswith("# "):
                doc.add_heading(line_str.replace("# ", ""), level=0)
            elif line_str.startswith("## "):
                doc.add_heading(line_str.replace("## ", ""), level=1)
            elif line_str.startswith("### "):
                doc.add_heading(line_str.replace("### ", ""), level=2)
            elif line_str.startswith("- "):
                doc.add_paragraph(line_str.replace("- ", ""), style="List Bullet")
            elif line_str.startswith("|") and line_str.endswith("|"):
                if "---" in line_str:
                    continue  # Table divider
                cols = [c.strip() for c in line_str.split("|")[1:-1]]
                table_rows.append(cols)
                in_table = True
            else:
                if in_table:
                    # Flush table
                    if table_rows:
                        num_cols = len(table_rows[0])
                        table = doc.add_table(rows=len(table_rows), cols=num_cols)
                        table.style = "Table Grid"
                        for r_idx, row in enumerate(table_rows):
                            for c_idx, cell_value in enumerate(row):
                                table.cell(r_idx, c_idx).text = cell_value
                    table_rows = []
                    in_table = False
                doc.add_paragraph(line_str)

        # Catch trailing table
        if in_table and table_rows:
            table = doc.add_table(rows=len(table_rows), cols=len(table_rows[0]))
            table.style = "Table Grid"
            for r_idx, row in enumerate(table_rows):
                for c_idx, cell_value in enumerate(row):
                    table.cell(r_idx, c_idx).text = cell_value

        out_path = os.path.join(settings.ARTIFACTS_DIR, f"{filename_prefix}.docx")
        doc.save(out_path)
        return out_path

    @staticmethod
    def generate_pdf(markdown_text: str, filename_prefix: str) -> str:
        # Format HTML with enterprise styling
        html_body = []
        lines = markdown_text.split("\n")
        in_table = False
        table_rows = []

        for line in lines:
            l = line.strip()
            if not l or l == "---":
                continue
            if l.startswith("# "):
                html_body.append(f"<h1>{l.replace('# ', '')}</h1>")
            elif l.startswith("## "):
                html_body.append(f"<h2>{l.replace('## ', '')}</h2>")
            elif l.startswith("### "):
                html_body.append(f"<h3>{l.replace('### ', '')}</h3>")
            elif l.startswith("- "):
                html_body.append(f"<li>{l.replace('- ', '')}</li>")
            elif l.startswith("|") and l.endswith("|"):
                if "---" in l:
                    continue
                cols = [c.strip() for c in l.split("|")[1:-1]]
                table_rows.append(cols)
                in_table = True
            else:
                if in_table:
                    # Render table
                    rows_html = "".join(
                        ["<tr>" + "".join([f"<td>{c}</td>" for c in row]) + "</tr>" for row in table_rows]
                    )
                    html_body.append(f"<table border='1' cellspacing='0' cellpadding='6'>{rows_html}</table>")
                    table_rows = []
                    in_table = False
                html_body.append(f"<p>{l}</p>")

        html_template = f"""
        <html>
        <head>
            <style>
                body {{ font-family: 'Helvetica Neue', Helvetica, Arial, sans-serif; margin: 40px; color: #1e293b; line-height: 1.6; }}
                h1 {{ color: #0f172a; border-bottom: 2px solid #2563eb; padding-bottom: 8px; font-size: 26px; }}
                h2 {{ color: #1e3a8a; margin-top: 25px; border-bottom: 1px solid #cbd5e1; padding-bottom: 4px; font-size: 20px; }}
                h3 {{ color: #334155; margin-top: 18px; font-size: 16px; }}
                p, li {{ font-size: 13px; }}
                table {{ width: 100%; border-collapse: collapse; margin-top: 15px; margin-bottom: 20px; font-size: 12px; }}
                th, td {{ border: 1px solid #cbd5e1; padding: 8px; text-align: left; }}
                tr:nth-child(even) {{ background-color: #f8fafc; }}
            </style>
        </head>
        <body>
            {''.join(html_body)}
        </body>
        </html>
        """
        out_path = os.path.join(settings.ARTIFACTS_DIR, f"{filename_prefix}.pdf")
        HTML(string=html_template).write_pdf(out_path)
        return out_path


export_service = ExportService()