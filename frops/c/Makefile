CC:=cc
SOURCES:=src/main.c src/utils.c src/fconf.c src/model.c src/trainer.c
HEADERS:=src/alloc.h src/defaults.h src/fconf.h src/ftypes.h src/model.h src/trainer.h src/utils.h
EXT_SOURCES:=src/external/stb_impl.c src/external/zrand_impl.c
CFLAGS:=-Wall -Isrc/ -Isrc/external
LDFLAGS:=-lm
TARGET:=frops

.PHONY: build run fmt

all: run

fmt:
	@clang-format -i -style=file --verbose $(SOURCES) $(HEADERS)

build:
	$(CC) $(CFLAGS) -o $(TARGET) $(SOURCES) $(EXT_SOURCES) $(LDFLAGS)

run: build
	./$(TARGET)
