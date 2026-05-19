import os
import subprocess
from google.genai import types

def run_python_file(working_directory, file_path, args=None):
    try:
        absolute_working_dir= os.path.abspath(working_directory)
        target_dir = os.path.normpath(os.path.join(absolute_working_dir, file_path))
        commonpath = os.path.commonpath([absolute_working_dir,target_dir])
        if commonpath != absolute_working_dir:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
        if not os.path.isfile(target_dir):
            return f'Error: "{file_path}" does not exist or is not a regular file'
        if not target_dir.endswith(".py"):
             return f'Error: "{file_path}" is not a Python file'
        command = ["python", target_dir]
        if args != None:
            command = command + args
        result = subprocess.run(command, cwd=absolute_working_dir,text=True,timeout=30.0, capture_output=True)
        parts = []
        if result.returncode !=0:
            parts.append(f"Process exited with code {result.returncode}")
        if result.stdout == "" and result.stderr == "":
            parts.append("No output produced")
        else:
            if result.stdout:
                parts.append(f"STDOUT: {result.stdout}")
            if result.stderr:
                parts.append(f"STDERR: {result.stderr}")
            
        output_string = "\n".join(parts)
        return output_string
    
    except Exception as e:
            return f"Error: executing Python file: {e}"

schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="runs a specific python file and returns the result",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        required=["file_path"],
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Path to the file",
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                description="Arguments for the python file",
                items=types.Schema(
                    type=types.Type.STRING
                ),
            ),
        },
    ),
)
    
    