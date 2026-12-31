TARGET=frops

.PHONY: build run fmt clean configure

all: run

configure:
	cc -o nob nob.c

fmt:
	./nob fmt
build:
	./nob

run: build
	./nob run

