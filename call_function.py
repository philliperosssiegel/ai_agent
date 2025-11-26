from functions.get_files_info import schema_get_files_info, get_files_info
from functions.get_file_content import schema_get_file_content, get_file_content
from functions.write_file import schema_write_file, write_file
from functions.run_python_file import schema_run_python_file, run_python_file
from config import working_directory

import google.genai.types as types

available_functions = types.Tool(
    function_declarations=[
        schema_get_files_info,
        schema_get_file_content,
        schema_run_python_file,
        schema_write_file
    ]
)

def call_function(function_call_part, verbose=False):
    if verbose:
        print(f"Calling function: {function_call_part.name}({function_call_part.args})")
    else:
        print(f" - Calling function: {function_call_part.name}")
    
    # function_call_part.args['working_directory'] = './calculator'
    args = dict(function_call_part.args)
    args["working_directory"] = working_directory
    
    # return_content = types.Content(
    #     role="tool",
    #     parts=[
    #         types.Part.from_function_response(
    #             name=,
    #             response={"error": f"Unknown function: {function_name}"},
    #         )
    #     ],
    # )

    # def return_content_constructor(function_name: str, error=False):
    #     if error:
    #         return types.Content(
    #             role="tool",
    #             parts=[
    #                 types.Part.from_function_response(
    #                     name=function_name,
    #                     response={"error": f"Unknown function: {function_name}"},
    #                 )
    #             ],
    #         )
    #     else:
    #         return types.Content(
    #         role="tool",
    #         parts=[
    #             types.Part.from_function_response(
    #                 name=function_name,
    #                 response={"result": function_result},
    #             )
    #         ],
    #     )
    
    # match function_call_part.name:
    #     case "schema_get_files_info":
    #         return get_files_info(**function_call_part.args)
    #     case "schema_get_file_content":
    #         return get_file_content(**function_call_part.args)
    #     case "schema_run_python_file":
    #         return run_python_file(**function_call_part.args)
    #     case "schema_write_file":
    #         return write_file(**function_call_part.args)
    #     case _:

    function_dict = {
        "get_file_content": get_file_content,
        "get_files_info" : get_files_info,
        "write_file" : write_file,
        "run_python_file" : run_python_file
    }
    
    if function_call_part.name in function_dict:
        return types.Content(
            role="tool",
            parts=[
                types.Part.from_function_response(
                    name=function_call_part.name,
                    response={"result": function_dict[function_call_part.name](**args)},
                )
            ],
        )
    else:
        return types.Content(
            role="tool",
            parts=[
                types.Part.from_function_response(
                    name=function_call_part.name,
                    response={"error": f"Unknown function: {function_call_part.name}"},
                )
            ],
        )