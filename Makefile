.PHONY: build test demo grafico serve assets check clean
build:
	./bin/ara1438 --version
test:
	python3 -m unittest discover -s tests -v
demo:
	./bin/ara1438 demo
grafico:
	./bin/ara1438 grafico assets/grafico.svg
serve:
	./bin/ara1438 serve
assets:
	python3 tools/make_assets.py
check: test
	./bin/ara1438 grafico /tmp/ara1438-grafico-check.svg
	diff assets/grafico.svg /tmp/ara1438-grafico-check.svg
	./bin/ara1438 demo > /dev/null
	./bin/ara1438 catalog exemplo/catalogo.json > /dev/null
clean:
	find . -name __pycache__ -type d -prune -exec rm -rf {} +
