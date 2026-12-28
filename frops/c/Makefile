CC:=cc
SOURCES:=main.c fconf.c
CFLAGS:=-Wall
LDFLAGS:=
TARGET:=frops

.PHONY: build run fmt

all: run

fmt:
	@clang-format -i -style=file --verbose $(SOURCES)

build:
	$(CC) $(CFLAGS) -o $(TARGET) $(SOURCES) $(LDFLAGS)

run: build
	./$(TARGET)
