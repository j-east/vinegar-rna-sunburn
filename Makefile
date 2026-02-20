TEX = $(HOME)/Library/TinyTeX/bin/universal-darwin/pdflatex
TEXFLAGS = -interaction=nonstopmode
SRC = vinegar_rna_preprint.tex
PDF = vinegar_rna_preprint.pdf

.PHONY: all clean arxiv

all: $(PDF)

$(PDF): $(SRC)
	$(TEX) $(TEXFLAGS) $(SRC)
	$(TEX) $(TEXFLAGS) $(SRC)

clean:
	rm -f *.aux *.log *.out *.toc *.nav *.snm *.synctex.gz

arxiv: $(PDF) clean
	@echo "Ready for arXiv submission: $(SRC)"
	@echo "Upload only $(SRC) — no external dependencies."
