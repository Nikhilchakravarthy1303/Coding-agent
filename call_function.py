from google.genai import types

from functions.get_files_info import (
    get_files_info,
    schema_get_files_info
)

from functions.get_file_content import (
    get_file_content,
    schema_get_file_content
)

from functions.run_python_file import (
    run_python_file,
    schema_run_python_file
)

from functions.write_file import (
    write_file,
    schema_write_file
)


# -----------------------------
# AVAILABLE FUNCTION DECLARATIONS
# -----------------------------

available_functions = types.Tool(
    function_declarations=[

        schema_get_files_info,

        schema_get_file_content,

        schema_run_python_file,

        schema_write_file
    ]
)


# -----------------------------
# FUNCTION NAME -> REAL FUNCTION
# -----------------------------

function_map = {

    "get_files_info": get_files_info,

    "get_file_content": get_file_content,

    "run_python_file": run_python_file,

    "write_file": write_file
}


# -----------------------------
# EXECUTE FUNCTION
# -----------------------------

def call_function(function_call, verbose=False):

    # PRINT FUNCTION CALL

    if verbose:

        print(
            f"Calling function: "
            f"{function_call.name}"
            f"({function_call.args})"
        )

    else:
        print(f" - Calling function: {function_call.name}")


    # GET FUNCTION NAME

    function_name = function_call.name or ""


    # CHECK IF FUNCTION EXISTS

    if function_name not in function_map:

        return types.Content(
            role="tool",

            parts=[
                types.Part.from_function_response(
                    name=function_name,

                    response={
                        "error":
                        f"Unknown function: {function_name}"
                    },
                )
            ],
        )


    # COPY ARGUMENTS

    args = dict(function_call.args) if function_call.args else {}


    # FORCE WORKING DIRECTORY

    args["working_directory"] = "./"


    # ACTUAL FUNCTION EXECUTION

    function_result = function_map[function_name](**args)


    # RETURN RESULT

    return types.Content(
        role="tool",

        parts=[
            types.Part.from_function_response(
                name=function_name,

                response={
                    "result": function_result
                },
            )
        ],
    )
