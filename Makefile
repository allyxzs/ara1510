.PHONY: build test demo grafico serve assets check clean
build:
	./bin/ara1510 --version
test:
	python3 -m unittest discover -s tests -v
demo:
	./bin/ara1510 demo
grafico:
	./bin/ara1510 grafico assets/grafico.svg
serve:
	./bin/ara1510 serve
assets:
	python3 tools/make_assets.py
check: test
	./bin/ara1510 grafico /tmp/ara1510-grafico-check.svg
	diff assets/grafico.svg /tmp/ara1510-grafico-check.svg
	./bin/ara1510 demo > /dev/null
	./bin/ara1510 build exemplo/caso.json > /dev/null
clean:
	find . -name __pycache__ -type d -prune -exec rm -rf {} +
