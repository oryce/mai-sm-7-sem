LATEXMK = latexmk -xelatex -halt-on-error -file-line-error -interaction=nonstopmode -outdir=../build

.PHONY: pdf coursework theory

pdf: coursework theory

coursework:
	cd coursework && $(LATEXMK) kursovaya.tex

theory:
	cd theory && $(LATEXMK) teoriya-part1.tex teoriya-part2.tex teoriya-part3.tex
