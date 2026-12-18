from fpdf import FPDF


class PDF(FPDF):
    def header(self):
        self.set_font("helvetica", "B", 36)
        self.set_text_color(0, 0, 0)
        self.cell(0, 45, "CS50 Shirtificate", align="C", new_x="LMARGIN", new_y="NEXT")


def main():
    name = input("Name: ").strip()
    create_shirtificate(name, "shirtificate.png", "shirtificate.pdf")


def create_shirtificate(name, image_path, output_path):
    pdf = PDF(orientation="P", unit="mm", format="A4")
    pdf.set_auto_page_break(auto=False)
    pdf.add_page()

    img_width = pdf.epw
    img_y = 65
    pdf.image(image_path, x=pdf.l_margin, y=img_y, w=img_width)

    pdf.set_font("helvetica", "B", 24)
    pdf.set_text_color(255, 255, 255)
    pdf.set_xy(pdf.l_margin, img_y + 55)
    pdf.cell(img_width, 10, f"{name} took CS50", align="C")

    pdf.output(output_path)


if __name__ == "__main__":
    main()
