#define NOB_IMPLEMENTATION
#include "src/external/nob.h"

#define BUILD_FOLDER "build/"
#define SRC_FOLDER   "src/"
#define EXTERNAL_FOLDER SRC_FOLDER "external/"

#define CMD_RUN "run"
#define CMD_BUILD "build"
#define CMD_FORMAT "fmt"

#ifdef _WIN32
	#define TARGET "frops.exe"
#else
	#define TARGET "frops"
#endif

static const char * sources[] = {
	SRC_FOLDER "main.c",
	SRC_FOLDER "fconf.c",
	SRC_FOLDER "model.c",
	SRC_FOLDER "trainer.c",
	SRC_FOLDER "utils.c"
};

static const char * exsources[] = {
	EXTERNAL_FOLDER "stb_impl.c",
	EXTERNAL_FOLDER "zlib_impl.c",
};

static const char *headers[] = {
    "src/alloc.h",
    "src/defaults.h",
    "src/fconf.h",
    "src/ftypes.h",
    "src/model.h",
    "src/trainer.h",
    "src/utils.h",
};

bool buildProject(Nob_Cmd * cmd){
	if (!nob_mkdir_if_not_exists(BUILD_FOLDER)) return 1;

	Nob_File_Paths inputs = {0};

    nob_da_append_many(&inputs, sources, NOB_ARRAY_LEN(sources));
    nob_da_append_many(&inputs, exsources, NOB_ARRAY_LEN(exsources));
    nob_da_append_many(&inputs, headers, NOB_ARRAY_LEN(headers));
    nob_da_append(&inputs, "nob.c");

    int rebuild_is_needed = nob_needs_rebuild(TARGET, inputs.items, inputs.count);
    nob_da_free(inputs);

    if (rebuild_is_needed < 0) return false;
    if (rebuild_is_needed == 0) {
        nob_log(NOB_INFO, "%s is up to date :)", TARGET);
        return true;
    }

	#ifdef _MSC_VER
    nob_cmd_append(cmd, "cl", "/nologo", "/W4", "/Isrc", "/Isrc/external",
                   "/Fo:" BUILD_DIR, "/Fe:" TARGET);
	#else

		nob_cmd_append(cmd, "cc", "-Wall", "-Isrc/", "-Isrc/external", "-o", TARGET);
	#endif

	nob_da_append_many(cmd, sources, NOB_ARRAY_LEN(sources));
	nob_da_append_many(cmd, exsources, NOB_ARRAY_LEN(exsources));
	#ifndef _MSC_VER
    	nob_cmd_append(cmd, "-lm");
	#endif

    return nob_cmd_run(cmd);
}

bool formatProject(Nob_Cmd *cmd)
{
    nob_cmd_append(cmd, "clang-format", "-i", "-style=file", "--verbose");
    nob_da_append_many(cmd, sources, NOB_ARRAY_LEN(sources));
    nob_da_append_many(cmd, headers, NOB_ARRAY_LEN(headers));
    return nob_cmd_run(cmd);
}

bool cleanProject(void)
{
    if (!nob_file_exists(BUILD_FOLDER)) {
        nob_log(NOB_INFO, "%s does not exist, nothing to clean", BUILD_FOLDER);
        return true;
    }
    return nob_delete_directory_recursively("build");
}

bool runProject(Nob_Cmd * cmd, int argc, char ** argv){
	if (!buildProject(cmd)) {
		return 1;
	}

	#ifdef _WIN32
		nob_cmd_append(cmd, TARGET);
	#else
		nob_cmd_append(cmd, "./" TARGET);
	#endif

    nob_da_append_many(cmd, argv, argc);

	return nob_cmd_run(cmd);
}

int main(int argc, char ** argv){
	NOB_GO_REBUILD_URSELF_PLUS(argc, argv, EXTERNAL_FOLDER "nob.h");

	const char * prog = nob_shift(argv, argc);

	const char *subcmd = (argc > 0) ? nob_shift(argv, argc) : "build";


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
}
