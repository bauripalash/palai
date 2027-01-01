#define NOB_IMPLEMENTATION
#include "src/external/nob.h"

#define BUILD_DIR    "build/"
#define SRC_DIR      "src/"
#define EXTERNAL_DIR SRC_DIR "external/"

#define CMD_RUN      "run"
#define CMD_BUILD    "build"
#define CMD_FORMAT   "fmt"

#ifdef _WIN32
#define TARGET BUILD_DIR "frops.exe"
#else
#define TARGET BUILD_DIR "frops"
#endif

static const char *sources[] = {
    SRC_DIR "main.c", 
    SRC_DIR "fconf.c", 
    SRC_DIR "model.c", 
    SRC_DIR "trainer.c",
    SRC_DIR "utils.c"
};

static const char *exsources[] = {
    EXTERNAL_DIR "stb_impl.c",
    EXTERNAL_DIR "zlib_impl.c",
};

static const char *headers[] = {
    SRC_DIR "alloc.h",  
    SRC_DIR "defaults.h", 
    SRC_DIR "fconf.h",
    SRC_DIR "ftypes.h", 
    SRC_DIR "model.h",    
    SRC_DIR "trainer.h",
    SRC_DIR "utils.h",
};

bool buildProject(Nob_Cmd *cmd) {
    if (!nob_mkdir_if_not_exists(BUILD_DIR)) return false;

    Nob_File_Paths inputs = {0};

    nob_da_append_many(&inputs, sources, NOB_ARRAY_LEN(sources));
    nob_da_append_many(&inputs, exsources, NOB_ARRAY_LEN(exsources));
    nob_da_append_many(&inputs, headers, NOB_ARRAY_LEN(headers));
    nob_da_append(&inputs, "nob.c");

    int rebuild_is_needed =
        nob_needs_rebuild(TARGET, inputs.items, inputs.count);
    nob_da_free(inputs);

    if (rebuild_is_needed < 0) return false;
    if (rebuild_is_needed == 0) {
        nob_log(NOB_INFO, "%s is up to date :)", TARGET);
        return true;
    }

#ifdef _MSC_VER
    nob_cmd_append(
        cmd, "cl", "/nologo", "/W4", "/D_CRT_SECURE_NO_WARNINGS", "/Isrc", "/Isrc/external",
        "/Fo:" BUILD_DIR, "/Fe:" TARGET
    );
#else

    nob_cmd_append(
        cmd, "cc", "-Wall", "-Isrc/", "-Isrc/external", "-o", TARGET
    );
#endif

    nob_da_append_many(cmd, sources, NOB_ARRAY_LEN(sources));
    nob_da_append_many(cmd, exsources, NOB_ARRAY_LEN(exsources));
#ifndef _MSC_VER
    nob_cmd_append(cmd, "-lm");
#endif

    return nob_cmd_run(cmd);
}

bool formatProject(Nob_Cmd *cmd) {
    nob_cmd_append(cmd, "clang-format", "-i", "-style=file", "--verbose");
    nob_da_append_many(cmd, sources, NOB_ARRAY_LEN(sources));
    nob_da_append_many(cmd, headers, NOB_ARRAY_LEN(headers));
    nob_da_append_many(cmd, headers, NOB_ARRAY_LEN(exsources));
    return nob_cmd_run(cmd);
}

bool cleanProject(void) {
    if (!nob_file_exists(BUILD_DIR)) {
        nob_log(NOB_INFO, "%s does not exist, nothing to clean", BUILD_DIR);
        return true;
    }
    return nob_delete_directory_recursively(BUILD_DIR);
}

bool runProject(Nob_Cmd *cmd, int argc, char **argv) {
    if (!buildProject(cmd)) {
        return false;
    }

#ifdef _WIN32
    nob_cmd_append(cmd, TARGET);
#else
    nob_cmd_append(cmd, "./" TARGET);
#endif

    nob_da_append_many(cmd, argv, argc);

    return nob_cmd_run(cmd);
}

int main(int argc, char **argv) {
    NOB_GO_REBUILD_URSELF_PLUS(argc, argv, EXTERNAL_DIR "nob.h");

    const char *prog = nob_shift(argv, argc);

    const char *subcmd = (argc > 0) ? nob_shift(argv, argc) : CMD_BUILD;

    Nob_Cmd cmd = {0};

    if (strcmp(subcmd, CMD_BUILD) == 0) {
        if (!buildProject(&cmd)) return 1;
        return 0;
    }

    if (strcmp(subcmd, CMD_FORMAT) == 0) {
        if (!formatProject(&cmd)) return 1;
        return 0;
    }

    if (strcmp(subcmd, CMD_RUN) == 0) {
        if (!runProject(&cmd, argc, argv)) return 1;
        return 0;
    }

    if (strcmp(subcmd, "clean") == 0) {
        if (!cleanProject()) return 1;
        return 0;
    }

    nob_log(NOB_ERROR, "Unknown subcommand: %s", subcmd);
    nob_log(NOB_INFO, "Usage: %s [build|run|fmt|clean]", prog);
    return 1;
}
