.PHONY: pdf arxiv check

pdf:
	latexmk -pdf -interaction=nonstopmode -halt-on-error -outdir=build main.tex

arxiv: pdf
	tar -czf build/fimi-misp-arxiv.tar.gz main.tex screenshots/f1.png screenshots/f2.png screenshots/f3.png screenshots/review-lydora-panel.png

check:
	sh experiments/reproduce.sh
