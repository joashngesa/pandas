import argparse


def get_command():

    arg_parse = argparse.ArgumentParser(
        description="the file pattern, matching the files in the pipeline"
    )

    arg_parse.add_argument("--file_pattern", required=True, help="input file pattern")

    return arg_parse.parse_args()
