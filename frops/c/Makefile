CC:=cc
SOURCES:=src/main.c src/utils.c src/fconf.c src/model.c 
CFLAGS:=-Wall -Isrc/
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
