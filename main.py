import json
import os
import subprocess
from fpdf import FPDF

# --- CONFIGURATION ---
JSON_FILE = "lab_data.json"
OUTPUT_PDF = "Universal_Lab_Record.pdf"

class LabPDF(FPDF):
    def header(self):
        self.set_font('Arial', 'B', 16)
        self.cell(0, 10, 'Practical Lab Record', 0, 1, 'C')
        self.ln(5)
        self.line(10, 25, 200, 25)

    def footer(self):
        self.set_y(-15)
        self.set_font('Arial', 'I', 8)
        self.cell(0, 10, f'Page {self.page_no()}', 0, 0, 'C')

    def section(self, title, content, is_code=False):
        self.set_font('Arial', 'B', 12)
        self.set_fill_color(220, 230, 255) # Light Blue header
        self.cell(0, 8, title, 0, 1, 'L', fill=True)
        self.ln(2)
        
        # --- FIX STARTS HERE ---
        # If the AI gave us a list (like for Algorithm), join it into text
        if isinstance(content, list):
            content = "\n".join(content)
        
        # Make sure it's a string so fpdf doesn't crash
        content = str(content)
        # --- FIX ENDS HERE ---

        if is_code:
            self.set_font('Courier', '', 10)
            self.set_fill_color(245, 245, 245) # Gray bg for code
            self.multi_cell(0, 5, content, border=1, align='L', fill=True)
        else:
            self.set_font('Arial', '', 11)
            self.multi_cell(0, 5, content)
        self.ln(5)

def run_code(language, code):
    """Detects language and runs the code to capture output."""
    language = str(language).lower()
    
    # --- PYTHON ---
    if "python" in language:
        filename = "temp_script.py"
        with open(filename, "w") as f: f.write(code)
        try:
            res = subprocess.run(['python', filename], capture_output=True, text=True, timeout=5)
            return res.stdout if res.returncode == 0 else f"Error:\n{res.stderr}"
        finally:
            if os.path.exists(filename): os.remove(filename)

    # --- JAVA ---
    elif "java" in language:
        filename = "LabExperiment.java" 
        with open(filename, "w") as f: f.write(code)
        try:
            subprocess.run(['javac', filename], check=True, capture_output=True)
            res = subprocess.run(['java', 'LabExperiment'], capture_output=True, text=True, timeout=5)
            return res.stdout
        except Exception as e:
            return f"Java Error (Check class name is LabExperiment): {e}"
        finally:
            if os.path.exists(filename): os.remove(filename)
            if os.path.exists("LabExperiment.class"): os.remove("LabExperiment.class")

    # --- C++ ---
    elif "c++" in language or "cpp" in language:
        filename = "temp_code.cpp"
        exe = "temp_code.exe" if os.name == 'nt' else "./temp_code"
        with open(filename, "w") as f: f.write(code)
        try:
            subprocess.run(['g++', filename, '-o', 'temp_code'], check=True, capture_output=True)
            res = subprocess.run([exe], capture_output=True, text=True, timeout=5)
            return res.stdout
        except Exception as e:
            return f"C++ Error: {e}"
        finally:
            if os.path.exists(filename): os.remove(filename)
            if os.path.exists(exe): os.remove(exe)
            if os.path.exists("temp_code"): os.remove("temp_code")

    return "Language not supported for execution."

def generate_report():
    if not os.path.exists(JSON_FILE):
        print(f"❌ '{JSON_FILE}' missing. Ask Kiro to generate it first!")
        return

    with open(JSON_FILE, "r") as f:
        data = json.load(f)

    pdf = LabPDF()
    print("🚀 Generating PDF...")

    for exp in data:
        pdf.add_page()
        pdf.section(f"AIM: {exp.get('aim')}", "") 
        pdf.section("THEORY", exp.get('theory'))
        pdf.section("ALGORITHM", exp.get('algorithm'))
        
        code = exp.get('code')
        lang = exp.get('language')
        pdf.section(f"SOURCE CODE ({lang})", code, is_code=True)
        
        print(f"   ⚙️ Executing {lang} code...")
        output = run_code(lang, code)
        
        pdf.section("OUTPUT", output, is_code=True)
        pdf.section("CONCLUSION", exp.get('conclusion'))
        print("   ✅ Experiment added.")

    pdf.output(OUTPUT_PDF)
    print(f"🎉 Created: {OUTPUT_PDF}")

if __name__ == "__main__":
    generate_report()