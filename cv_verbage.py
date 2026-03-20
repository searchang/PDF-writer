from fpdf import FPDF
from fpdf.enums import XPos, YPos


class PDF(FPDF):
    def header(self):
        self.set_font('helvetica', 'B', 18)
        self.set_text_color(44, 62, 80)
        self.cell(0, 10, 'THE PROFESSIONAL ACTION VERB CHEAT SHEET', 
          new_x=XPos.LMARGIN, new_y=YPos.NEXT, align='C')
        self.ln(5)

    # def section_title(self, label):
    #     self.set_font('helvetica', 'B', 12)
    #     self.set_fill_color(230, 230, 230)
    #     self.set_text_color(0)
    #     self.cell(0, 8, f"  {label}", new_x=XPos.LMARGIN, new_y=YPos.NEXT, align='L', fill=True)
    #     self.ln(2)
    def section_title(self, label):
        # 1. Force a reset to the left margin before drawing the header
        self.set_x(self.l_margin)

        self.set_font('helvetica', 'B', 14)
        self.set_fill_color(235, 237, 239) 
        self.set_text_color(44, 62, 80)
        self.cell(0, 8, f"  {label}", new_x=XPos.LMARGIN, new_y=YPos.NEXT, align='L', fill=True)
        self.ln(2)


    def word_list(self, words):
        # 1. Clean the input: Ensure it's a string
        line = ", ".join(words) if isinstance(words, list) else words
        
        # 2. Reset X to the left margin to maximize horizontal space
        self.set_x(self.l_margin)
        
        # 3. Check for the error-prone state
        # If self.get_x() + some_buffer > self.w - self.r_margin:
        #     self.ln()
        
        self.multi_cell(0, 6, line)
        self.ln(10)

pdf = PDF()
pdf.add_page()

# Leadership & Project Management
pdf.section_title("LEADERSHIP, STRATEGY & PROJECT MANAGEMENT")
pdf.word_list(["Directed", "Facilitated", "Coordinated", "Planned", "Prioritized", "Executed", "Supervised", "Delegated", "Achieved", "Administered", "Arranged", "Chaired", "Headed", "Managed", "Operated", "Orchestrated", "Organized", "Oversaw", "Produced", "Programmed", "Spearheaded", "Aligned", "Cultivated", "Enabled", "Fostered", "Guided", "Hired", "Mentored", "Mobilized", "Motivated", "Recruited", "Shaped", "Taught", "Trained", "Unified", "United"])

# Technical & Engineering
pdf.section_title("TECHNICAL, DEVELOPMENT & ENGINEERING")
pdf.word_list(["Devised", "Coded", "Deployed", "Restructured", "Tested", "Diagnosed", "Calculated", "Troubleshooted", "Computed", "Installed", "Assembled", "Automated", "Architected", "Engineered", "Overhauled", "Validated", "Manufactured", "Debugged", "Created", "Designed", "Developed", "Optimized", "Implemented", "Upgraded", "Integrated", "Modernized", "Modified", "Redesigned", "Refined", "Configured", "Monitored", "Resolved", "Secured", "Maintained"])

# Data & Analysis
pdf.section_title("DATA SCIENCE, ANALYSIS & PREDICTION")
pdf.word_list(["Analyzed", "Forecasted", "Predicted", "Interpreted", "Validated", "Extracted", "Modeled", "Visualized", "Synthesized", "Estimated", "Conceptualized", "Segmented", "Standardized", "Extrapolated", "Discovered", "Digitized", "Clarified", "Converted"])

# Impact & Efficiency
pdf.section_title("IMPACT, EFFICIENCY & REVENUE")
pdf.word_list(["Accelerated", "Amplified", "Boosted", "Capitalized", "Conserved", "Consolidated", "Decreased", "Deducted", "Delivered", "Enhanced", "Expanded", "Expedited", "Furthered", "Gained", "Generated", "Improved", "Increased", "Lifted", "Maximized", "Outpaced", "Reconciled", "Reduced", "Saved", "Stimulated", "Sustained", "Yielded", "Simplified", "Streamlined", "Strengthened", "Transformed", "Updated", "Revamped", "Revitalized", "Reorganized"])

# Resources & Negotiation
pdf.section_title("RESOURCES, FUNDING & PARTNERSHIPS")
pdf.word_list(["Acquired", "Closed", "Forged", "Navigated", "Negotiated", "Partnered", "Pitched", "Secured", "Signed", "Sourced", "Upsold", "Launched", "Pioneered", "Proposed", "Established", "Formalized", "Formed", "Formulated", "Incorporated", "Initiated", "Instituted", "Introduced"])

pdf_output = "C:\\Users\\sc149\\OneDrive\\Documents\\GitHub\\PDF-writer\\cv_verbage.pdf"
# pdf_output = "~//data/Professional_Action_Verbs_Cheat_Sheet.pdf"
pdf.output(pdf_output)
print(pdf_output)