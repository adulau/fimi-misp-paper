.PHONY: pdf arxiv check

pdf:
	latexmk -pdf -interaction=nonstopmode -halt-on-error -outdir=build main.tex

arxiv: pdf
	tar -czf build/fimi-misp-arxiv.tar.gz main.tex

check:
	sh experiments/reproduce.sh
