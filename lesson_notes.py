LESSONS = [
    {
        "title": "Python Setup",
        "summary": (
            "Initialized the project with uv, created the virtual environment, pinned the "
            "starter dependencies, and verified the repository could run a minimal main.py "
            "through uv in the isolated environment."
        ),
    },
    {
        "title": "Gemini API",
        "summary": (
            "Connected the project to Google's Gemini API by loading GEMINI_API_KEY from "
            "a local .env file, constructing a genai client, and issuing the first "
            "generate_content request to gemini-2.5-flash."
        ),
    },
    {
        "title": "Token Metadata",
        "summary": (
            "Added response usage reporting so the CLI can show prompt and response token "
            "counts, which helps track API usage and detect failures where usage metadata "
            "is unexpectedly missing."
        ),
    },
    {
        "title": "User Input",
        "summary": (
            "Replaced the hard-coded Gemini prompt with a required command-line argument "
            "using argparse so the CLI can answer arbitrary user prompts without changing "
            "source code."
        ),
    },
    {
        "title": "Multiple Messages",
        "summary": (
            "Moved from sending a raw prompt string to sending a list of types.Content "
            "messages with explicit roles, which establishes the conversation structure "
            "needed for later multi-step agent behavior."
        ),
    },
    {
        "title": "Verbose Output",
        "summary": (
            "Introduced the optional --verbose flag so debug metadata such as the user "
            "prompt and token counts can be shown during development without making the "
            "default CLI output noisy."
        ),
    },
    {
        "title": "Calculator App",
        "summary": (
            "Added the sample calculator project the agent will eventually inspect and "
            "modify, including its evaluator, JSON renderer, CLI entrypoint, and unit "
            "tests for arithmetic and invalid-expression handling."
        ),
    },
    {
        "title": "Get Files",
        "summary": (
            "Implemented a filesystem tool that safely lists files relative to an allowed "
            "working directory, reports file size and directory status, and rejects any "
            "attempt to escape the permitted project scope."
        ),
    },
    {
        "title": "Get File Content",
        "summary": (
            "Added a scoped file-reading tool that returns file contents as text, guards "
            "against paths outside the working directory, and truncates large files so the "
            "LLM does not consume excessive tokens."
        ),
    },
    {
        "title": "Write Files",
        "summary": (
            "Added a scoped file-writing tool that can create or overwrite files inside the "
            "permitted working directory while rejecting any path that would escape the "
            "sandboxed project scope."
        ),
    },
    {
        "title": "Run Python",
        "summary": (
            "Added a controlled execution tool that can run Python files from the allowed "
            "working directory, pass arguments through safely, and report stdout, stderr, "
            "and exit status back to the agent."
        ),
    },
    {
        "title": "System Prompt",
        "summary": (
            "Defined the shared agent instruction text that tells Gemini how to behave, "
            "which tools are available, and how to stay scoped to the allowed working "
            "directory while completing future coding tasks."
        ),
    },
    {
        "title": "Function Declaration",
        "summary": (
            "Introduced the Gemini function declaration layer so the agent can advertise "
            "tool schemas to the model, bind model-selected tool calls back to Python, "
            "and prepare for multi-step agent loops."
        ),
    },
    {
        "title": "More Declarations",
        "summary": (
            "Expanded the tool definitions with additional function declarations for file "
            "reading, file writing, and Python execution so the agent can choose from a "
            "broader set of structured actions."
        ),
    },
    {
        "title": "Calling Functions",
        "summary": (
            "Wired the model-selected function calls back into Python so the agent can invoke "
            "registered tools, feed the results back to Gemini, and iterate through tool-use "
            "steps as part of a conversation loop."
        ),
    },
    {
        "title": "Agent Loop",
        "summary": (
            "Extended the agent to keep cycling through model responses and tool calls until "
            "the task is done, which is the core loop that makes the CLI behave like a real "
            "coding agent rather than a one-shot prompt wrapper."
        ),
    },
    {
        "title": "Update Code",
        "summary": (
            "Adjusted the agent's code to incorporate the current tool and loop behavior, "
            "keeping the implementation aligned with the growing function-calling workflow "
            "described by the earlier lessons."
        ),
    },
]
