
install:
	pip install -e .

test:
	pytest

build:
	docker build -t sea-sec-cli .

report:
	python sea_sec/reporter.py scans/*.txt --output reports/report.html
