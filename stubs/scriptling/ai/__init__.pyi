"""
Scriptling AI Library - Type stubs for IntelliSense support.

This library provides AI and LLM functions for interacting with multiple
AI provider APIs including OpenAI, Claude, Gemini, Ollama, ZAI, Mistral, and Grok.
"""

from typing import Literal, Optional, Any, Callable, Union

# Provider constants
OPENAI: str
CLAUDE: str
GEMINI: str
OLLAMA: str
ZAI: str
MISTRAL: str
GROK: str

# Type aliases
ProviderType = Literal["openai", "claude", "gemini", "ollama", "zai", "mistral", "grok"]
Capability = Literal["responses", "responses_emulated", "embeddings", "decision"]

class ToolRegistry:
    """
    Registry for AI tool definitions.

    Tools allow AI models to call functions with structured parameters.
    """

    def add(
        self,
        name: str,
        description: str,
        params: dict[str, str],
        handler: Callable[[dict[str, Any]], Any]
    ) -> None:
        """
        Add a tool to the registry.

        Parameters:
            name: Tool name (e.g., "read_file")
            description: Tool description for the AI
            params: Parameter definitions mapping name to type string.
                    Accepted types: "string", "integer", "number", "boolean",
                    "array", "object". Aliases: "int" -> "integer",
                    "float" -> "number", "str" -> "string", "bool" -> "boolean",
                    "dict" -> "object", "list" -> "array".
                    Append "?" to mark a parameter as optional.
                    Example: {"path": "string", "limit": "int?"}
            handler: Function to execute when tool is called, receives arguments dict
        """
        ...

    def add_mcp_tools(self) -> int:
        """
        Add the tools this script defines with @mcp.tool, so an agent can call them.

        Each tool gets the parameters, types and descriptions that the decorator
        and the function's signature give, and its arguments arrive as keyword
        arguments converted to their declared types. Call it after the decorated
        functions are defined. A tool already registered under the same name is
        replaced.

        Returns:
            The number of tools added

        Example:
            import scriptling.ai as ai
            import scriptling.runtime.mcp as mcp

            @mcp.tool("Add two numbers", params={"a": {"type": "int"}, "b": {"type": "int"}})
            def add(a, b):
                return a + b

            tools = ai.ToolRegistry()
            tools.add_mcp_tools()
        """
        ...

    def build(self) -> list[dict[str, Any]]:
        """
        Build OpenAI-compatible tool schemas.

        Returns:
            List of tool schema dicts suitable for passing to completion requests
        """
        ...

    def get_handler(self, name: str) -> Callable[[dict[str, Any]], Any]:
        """
        Get tool handler by name.

        Parameters:
            name: Tool name

        Returns:
            Tool handler function
        """
        ...

class ChatStream:
    """Stream object for chat completions."""

    def next(self) -> Optional[dict[str, Any]]:
        """
        Get the next chunk from the stream.

        Returns:
            The next response chunk, or None if the stream is complete
        """
        ...

    def next_timeout(self, timeout: Optional[float]) -> Optional[dict[str, Any]]:
        """
        Get the next chunk from the stream, but stop waiting after a timeout.

        Parameters:
            timeout: Timeout in seconds; None or 0 waits without one

        Returns:
            The next response chunk, {"timed_out": True}, or None if the stream is complete
        """
        ...

    def err(self) -> Optional[str]:
        """
        Get any error from the stream.

        A stream line over the interpreter's value or memory limit stops the
        stream with an error starting "AI response too large" (collect_stream()
        raises it as MemoryError).

        Returns:
            Error message, or None if no error
        """
        ...

    def close(self) -> None:
        """
        Stop the stream and release its connection.

        Cancels the request behind the stream. Call it when a script stops
        reading a stream before the end, so the connection is not held open
        until the stream is collected; next() returns None afterwards and
        err() reports no error for the cancellation itself. A stream read to
        the end, or stopped by an error, releases itself.
        """
        ...

    def retry(self) -> Optional[dict[str, Any]]:
        """
        Get retry metadata for the stream.

        Returns retry metadata if the connection was retried before streaming began,
        or None if no retries occurred. Blocks until retry metadata is available.

        Returns:
            Dict with attempts (int), rate_limit_hit (bool), and total_backoff (float),
            or None if no retries occurred
        """
        ...

class ResponseStream:
    """Stream object for Responses API."""

    def next(self) -> Optional[dict[str, Any]]:
        """
        Get the next event from the response stream.

        Event types:
            - "response.output_text.delta": {type, delta, item_id, output_index, content_index}
            - "response.output_text.done": {type, text, item_id, output_index, content_index}
            - "response.completed": {type, response} where response is the full ResponseObject

        Returns:
            The next event dict, or None if the stream is complete

        Raises:
            MemoryError: "AI response too large..." if a stream line exceeds the
                interpreter's value or memory limit (--max-value-bytes / --memory-limit)
        """
        ...

class OpenAIClient:
    """AI client for making API calls to supported services."""

    def completion(
        self,
        model: str,
        messages: Union[str, list[dict[str, Any]]],
        *,
        system_prompt: Optional[str] = None,
        tools: Optional[list[dict[str, Any]]] = None,
        temperature: Optional[float] = None,
        top_p: Optional[float] = None,
        max_tokens: Optional[int] = None,
        extra_body: Optional[dict[str, Any]] = None,
        timeout: Optional[float] = None
    ) -> dict[str, Any]:
        """
        Create a chat completion.

        Parameters:
            model: Model identifier (e.g., "gpt-4", "gpt-3.5-turbo")
            messages: Either a string (user message) or a list of message dicts
            system_prompt: System prompt to use when messages is a string
            tools: List of tool schema dicts from ToolRegistry.build()
            temperature: Sampling temperature (0.0-2.0)
            top_p: Nucleus sampling threshold (0.0-1.0)
            max_tokens: Maximum tokens to generate
            extra_body: Provider-specific fields to merge into the request body
            timeout: Request timeout in seconds

        Returns:
            Response dict containing id, choices, usage, etc.

        Raises:
            MemoryError: "AI response too large..." if the response body exceeds the
                interpreter's value or memory limit (--max-value-bytes / --memory-limit)
        """
        ...

    def completion_stream(
        self,
        model: str,
        messages: Union[str, list[dict[str, Any]]],
        *,
        system_prompt: Optional[str] = None,
        tools: Optional[list[dict[str, Any]]] = None,
        temperature: Optional[float] = None,
        top_p: Optional[float] = None,
        max_tokens: Optional[int] = None,
        extra_body: Optional[dict[str, Any]] = None,
        timeout: Optional[float] = None
    ) -> ChatStream:
        """
        Create a streaming chat completion.

        Parameters:
            model: Model identifier (e.g., "gpt-4", "gpt-3.5-turbo")
            messages: Either a string (user message) or a list of message dicts
            system_prompt: System prompt to use when messages is a string
            tools: List of tool schema dicts from ToolRegistry.build()
            temperature: Sampling temperature (0.0-2.0)
            top_p: Nucleus sampling threshold (0.0-1.0)
            max_tokens: Maximum tokens to generate
            extra_body: Provider-specific fields to merge into the request body
            timeout: Overall request timeout in seconds

        Returns:
            ChatStream object with a next() method
        """
        ...

    def models(self) -> dict[str, Any]:
        """
        List available models.

        Returns:
            Response dict with object and data fields. data contains the model list.
        """
        ...

    def supports(self, capability: Capability) -> bool:
        """
        Check a client capability.

        "responses" means the provider's native Responses API (OpenAI, Grok);
        "responses_emulated" means the Responses API emulated over chat
        completions, with responses stored in this process. Every client reports
        exactly one of the two. "embeddings" and "decision" report whether
        embedding() and decide() work.

        Parameters:
            capability: Capability name

        Returns:
            True if supported
        """
        ...

    def response_create(
        self,
        model: str,
        input: Union[str, list[Any]],
        *,
        system_prompt: Optional[str] = None,
        instructions: Optional[str] = None,
        previous_response_id: Optional[str] = None,
        tools: Optional[list[dict[str, Any]]] = None,
        store: bool = True,
        background: bool = False,
        extra_body: Optional[dict[str, Any]] = None
    ) -> dict[str, Any]:
        """
        Create a response using the OpenAI Responses API.

        Parameters:
            model: Model identifier (e.g., "gpt-4o", "gpt-4")
            input: Either a string (user message content) or a list of input items
            system_prompt: System prompt to use when input is a string
            instructions: Instructions for this request (not carried over to later turns)
            previous_response_id: Continue the conversation of this response
            tools: Tool definitions, e.g. from ToolRegistry.build(); the model's calls are
                returned for the script to run (see tool_calls() and tool_outputs())
            store: Set False to keep nothing: the response can't be retrieved or continued
            background: If true, runs asynchronously and returns immediately
            extra_body: Provider-specific fields to merge into the request body

        Returns:
            Response object with id, status, output, usage, etc.

        Raises:
            MemoryError: "AI response too large..." if the response body exceeds the
                interpreter's value or memory limit (--max-value-bytes / --memory-limit)
        """
        ...

    def response_get(self, id: str) -> dict[str, Any]:
        """
        Get a response by ID.

        Parameters:
            id: Response ID

        Returns:
            Response object with id, status, output, usage, etc.

        Raises:
            MemoryError: "AI response too large..." if the response body exceeds the
                interpreter's value or memory limit (--max-value-bytes / --memory-limit)
        """
        ...

    def response_cancel(self, id: str) -> dict[str, Any]:
        """
        Cancel a response.

        Parameters:
            id: Response ID to cancel

        Returns:
            Cancelled response object
        """
        ...

    def response_delete(self, id: str) -> None:
        """
        Delete a response by ID.

        Parameters:
            id: Response ID to delete
        """
        ...

    def response_stream(
        self,
        model: str,
        input: Union[str, list[Any]],
        *,
        system_prompt: Optional[str] = None,
        instructions: Optional[str] = None,
        previous_response_id: Optional[str] = None,
        tools: Optional[list[dict[str, Any]]] = None,
        store: bool = True,
        extra_body: Optional[dict[str, Any]] = None
    ) -> ResponseStream:
        """
        Stream a response using the Responses API.

        Parameters:
            model: Model identifier (e.g., "gpt-4o", "gpt-4")
            input: Either a string (user message content) or a list of input items
            system_prompt: System prompt to use when input is a string
            instructions: Instructions for this request (not carried over to later turns)
            previous_response_id: Continue the conversation of this response
            tools: Tool definitions; calls arrive as function_call output items
            store: Set False to keep nothing: the response can't be retrieved or continued
            extra_body: Provider-specific fields to merge into the request body

        Returns:
            ResponseStream object with a next() method
        """
        ...

    def response_compact(
        self,
        model: str,
        *,
        previous_response_id: Optional[str] = None,
        input: Optional[Union[str, list[Any]]] = None,
        instructions: Optional[str] = None
    ) -> dict[str, Any]:
        """
        Compact a conversation into a short output to continue from.

        Compacts the conversation of previous_response_id (if given) followed by
        input. Pass the result's output as the input of the next response_create()
        call, adding the new message, instead of previous_response_id.

        Parameters:
            model: Model used for compaction
            previous_response_id: Response whose conversation to compact
            input: Further conversation to include
            instructions: Instructions the conversation was run under

        Returns:
            Compaction dict with id, object ("response.compaction"), output and usage

        Raises:
            MemoryError: "AI response too large..." if the response body exceeds the
                interpreter's value or memory limit (--max-value-bytes / --memory-limit)
        """
        ...

    def embedding(
        self,
        model: str,
        input: Union[str, list[str]]
    ) -> dict[str, Any]:
        """
        Create an embedding vector for the given input text(s).

        Parameters:
            model: Model identifier (e.g., "text-embedding-3-small")
            input: Input text(s) to embed - can be a string or list of strings

        Returns:
            Response containing data (list of embeddings), model, and usage
        """
        ...

    def ask(
        self,
        model: str,
        messages: Union[str, list[dict[str, Any]]],
        *,
        system_prompt: Optional[str] = None,
        tools: Optional[list[dict[str, Any]]] = None,
        temperature: Optional[float] = None,
        top_p: Optional[float] = None,
        max_tokens: Optional[int] = None
    ) -> str:
        """
        Quick completion that returns text directly (thinking blocks removed).

        Parameters:
            model: Model identifier (e.g., "gpt-4", "gpt-3.5-turbo")
            messages: Either a string (user message) or a list of message dicts
            system_prompt: System prompt to use when messages is a string
            tools: List of tool schema dicts from ToolRegistry.build()
            temperature: Sampling temperature (0.0-2.0)
            top_p: Nucleus sampling threshold (0.0-1.0)
            max_tokens: Maximum tokens to generate

        Returns:
            The response text with thinking blocks removed
        """
        ...

    def completion_parallel(
        self,
        model: str,
        messages_list: list[Union[str, list[dict[str, Any]]]],
        *,
        max_parallel: int = 1,
        system_prompt: Optional[str] = None,
        tools: Optional[list[dict[str, Any]]] = None,
        temperature: Optional[float] = None,
        top_p: Optional[float] = None,
        max_tokens: Optional[int] = None,
        extra_body: Optional[dict[str, Any]] = None,
        timeout: Optional[float] = None
    ) -> list[dict[str, Any]]:
        """
        Run multiple chat completions in parallel with adaptive concurrency.

        When a rate limit (429) is detected, parallelism is automatically halved
        and workers pause briefly. Rate limit retries are handled by the client.

        Parameters:
            model: Model identifier (e.g., "gpt-4", "gpt-3.5-turbo")
            messages_list: List of messages, where each element is a string or list of message dicts
            max_parallel: Maximum number of concurrent requests. Default: 1
            system_prompt: System prompt to use when messages is a string
            tools: List of tool schema dicts from ToolRegistry.build()
            temperature: Sampling temperature (0.0-2.0)
            top_p: Nucleus sampling threshold (0.0-1.0)
            max_tokens: Maximum tokens to generate
            extra_body: Provider-specific fields to merge into the request body
            timeout: Request timeout in seconds

        Returns:
            List of response dicts in the same order as messages_list.
            Each dict may include a "retry" key if retries occurred:
            {"attempts": int, "rate_limit_hit": bool, "total_backoff": float}

        Raises:
            MemoryError: "AI response too large..." if the response body exceeds the
                interpreter's value or memory limit (--max-value-bytes / --memory-limit)
        """
        ...

    def ask_parallel(
        self,
        model: str,
        messages_list: list[Union[str, list[dict[str, Any]]]],
        *,
        max_parallel: int = 1,
        system_prompt: Optional[str] = None,
        tools: Optional[list[dict[str, Any]]] = None,
        temperature: Optional[float] = None,
        top_p: Optional[float] = None,
        max_tokens: Optional[int] = None,
        extra_body: Optional[dict[str, Any]] = None,
        timeout: Optional[float] = None
    ) -> list[str]:
        """
        Run multiple ask completions in parallel with adaptive concurrency.

        When a rate limit (429) is detected, parallelism is automatically halved
        and workers pause briefly. Rate limit retries are handled by the client.
        Returns text with thinking blocks removed.

        Parameters:
            model: Model identifier (e.g., "gpt-4", "gpt-3.5-turbo")
            messages_list: List of messages, where each element is a string or list of message dicts
            max_parallel: Maximum number of concurrent requests. Default: 1
            system_prompt: System prompt to use when messages is a string
            tools: List of tool schema dicts from ToolRegistry.build()
            temperature: Sampling temperature (0.0-2.0)
            top_p: Nucleus sampling threshold (0.0-1.0)
            max_tokens: Maximum tokens to generate

        Returns:
            List of response text strings in the same order as messages_list

        Raises:
            MemoryError: "AI response too large..." if the response body exceeds the
                interpreter's value or memory limit (--max-value-bytes / --memory-limit)
        """
        ...

    def Pipeline(
        self,
        model: str,
        *,
        max_parallel: int = 1,
        ask: bool = False,
        system_prompt: Optional[str] = None,
        tools: Optional[list[dict[str, Any]]] = None,
        temperature: Optional[float] = None,
        top_p: Optional[float] = None,
        max_tokens: Optional[int] = None,
        extra_body: Optional[dict[str, Any]] = None,
        timeout: Optional[float] = None
    ) -> "Pipeline":
        """
        Create a streaming completion pipeline.

        Creates a Pipeline that starts processing requests immediately as they are
        added via add(), up to max_parallel concurrent requests at a time. Call
        complete() to wait for all results. This allows prompt generation and
        inference to overlap.

        Parameters:
            model: Model identifier (e.g., "gpt-4", "gpt-3.5-turbo")
            max_parallel: Maximum concurrent requests. Default: 1
            ask: If True, return plain text strings instead of response dicts. Default: False
            system_prompt: System prompt applied to each string message
            tools: List of tool schema dicts from ToolRegistry.build()
            temperature: Sampling temperature (0.0-2.0)
            top_p: Nucleus sampling threshold (0.0-1.0)
            max_tokens: Maximum tokens to generate
            extra_body: Provider-specific fields merged into every request body
            timeout: Request timeout in seconds

        Returns:
            Pipeline instance with add() and complete() methods

        Example:
            pipe = client.Pipeline("gpt-4", max_parallel=4)
            for row in dataset:
                pipe.add(build_prompt(row))
            results = pipe.complete()

            # Ask mode
            pipe = client.Pipeline("gpt-4", max_parallel=4, ask=True)
            for q in questions:
                pipe.add(q)
            answers = pipe.complete()
        """
        ...

class Pipeline:
    """AI completion pipeline that processes requests as they are added."""

    def add(
        self,
        message: Union[str, list[dict[str, Any]]]
    ) -> None:
        """
        Add a message to the pipeline.

        Queues a message for completion. Processing starts immediately as
        concurrency slots are available; you do not need to wait until
        complete() is called.

        Accepts the same message formats as completion() and ask():
          - str: simple user message; system_prompt (if set on the pipeline)
                 is applied automatically
          - list: full conversation as [{"role": ..., "content": ...}, ...] dicts;
                  system_prompt is ignored when a message list is passed

        Parameters:
            message: User message string, or list of message dicts

        Returns:
            None

        Example:
            # String shorthand
            pipe.add("What is the capital of France?")

            # Full message list
            pipe.add([
                {"role": "system", "content": "You are a geography expert."},
                {"role": "user",   "content": "What is the capital of France?"},
            ])
        """
        ...

    def complete(self) -> list[Any]:
        """
        Wait for all queued completions and return results.

        Closes the pipeline to new additions, waits for all in-flight requests
        to finish, and returns results in the same order as the add() calls.

        complete() may only be called once. Calling add() after complete() raises
        an error.

        Return value depends on the mode set at pipeline creation:
          - ask=False (default, completion mode): ordered list of response dicts,
            same structure as completion(). Access content with
            result["choices"][0]["message"]["content"].
          - ask=True (ask mode): ordered list of plain text strings, same as
            ask(). Thinking blocks are removed.

        Returns:
            list[dict] in completion mode, list[str] in ask mode

        Example:
            # Completion mode
            pipe = client.Pipeline("gpt-4", max_parallel=4)
            pipe.add("What is 2+2?")
            results = pipe.complete()
            print(results[0]["choices"][0]["message"]["content"])

            # Ask mode
            pipe = client.Pipeline("gpt-4", max_parallel=4, ask=True)
            pipe.add("What is 2+2?")
            answers = pipe.complete()
            print(answers[0])
        """
        ...

def Client(
    base_url: str,
    *,
    provider: ProviderType = "openai",
    api_key: str = "",
    max_tokens: int = 0,
    temperature: Optional[float] = None,
    top_p: Optional[float] = None,
    headers: Optional[dict[str, str]] = None,
    remote_servers: Optional[list[dict[str, str]]] = None,
    max_retries: int = 3,
    retry_backoff: float = 1.0,
    retry_on_rate_limit: bool = True,
    retry_on_server_error: bool = True,
    prompt_caching: bool = True
) -> OpenAIClient:
    """
    Create a new AI client.

    Parameters:
        base_url: Base URL of the API (defaults to https://api.openai.com/v1 if empty)
        provider: Provider type. Use constants: OPENAI, CLAUDE, GEMINI, OLLAMA, ZAI, MISTRAL, GROK
        api_key: API key for authentication
        max_tokens: Default max_tokens for all requests (Claude defaults to 4096 if not set)
        temperature: Default temperature for all requests (0.0-2.0)
        top_p: Default top_p for all requests (0.0-1.0)
        headers: Extra HTTP headers to include with every AI API request
        remote_servers: List of remote MCP server configs, each with:
            - base_url (str, required): URL of the MCP server
            - namespace (str, optional): Namespace prefix for tools
            - bearer_token (str, optional): Bearer token for authentication
        max_retries: Max retries for retryable errors (429, 5xx). Default: 3. Set -1 to disable
        retry_backoff: Base backoff in seconds between retries. Default: 1.0
        retry_on_rate_limit: Retry on 429 rate limit errors. Default: True
        retry_on_server_error: Retry on 5xx server errors. Default: True
        prompt_caching: Claude only: send prompt-caching breakpoints (system prompt,
            last tool, last message) so repeated prefixes are served from Anthropic's
            cache. Default: True

    Returns:
        Client instance with methods for API calls

    Example:
        # OpenAI API (default service)
        client = Client("", api_key="sk-...", max_tokens=2048, temperature=0.7)

        # Claude
        client = Client("https://api.anthropic.com", provider=CLAUDE, api_key="sk-ant-...")

        # LM Studio / Local LLM
        client = Client("http://127.0.0.1:1234/v1")

        # Custom request headers
        client = Client("", api_key="sk-...", headers={"X-Project": "docs-bot"})
    """
    ...

def extract_thinking(text: str) -> dict[str, Any]:
    """
    Extract thinking blocks from AI response.

    Supports multiple formats:
        - XML-style: <think...</think...
        - XML-style: <thinking>...</thinking>
        - Markdown code blocks: ```thinking\\n...\\n```
        - OpenAI <Thought>...</Thought> style

    Parameters:
        text: The AI response text to process

    Returns:
        Dict containing 'thinking' (list of extracted blocks) and 'content' (cleaned text)
    """
    ...

def text(response: dict[str, Any]) -> str:
    """
    Get text content from response (without thinking blocks).

    Parameters:
        response: Response from client.completion() or client.response_create()

    Returns:
        The response text with thinking blocks removed
    """
    ...

def thinking(response: dict[str, Any]) -> list[str]:
    """
    Get thinking blocks from response.

    Parameters:
        response: Chat completion response from client.completion()

    Returns:
        List of thinking block strings (empty if no thinking blocks)
    """
    ...

def tool_calls(response_or_message: Union[dict[str, Any], list[Any]]) -> list[dict[str, Any]]:
    """
    Extract normalized tool calls from a completion response, Responses API response,
    message dict, or tool call list. For a Responses API response each id is the call_id.

    Parameters:
        response_or_message: Completion or Responses API response, assistant message dict, or tool call list

    Returns:
        List of normalized tool call dicts with id, type, and function fields
    """
    ...

def execute_tool_calls(
    registry: ToolRegistry,
    tool_calls: list[dict[str, Any]]
) -> list[dict[str, Any]]:
    """
    Execute normalized tool calls using handlers from a ToolRegistry.

    A call missing a required parameter does not reach its handler: its
    result is an "Error: ..." message naming the missing parameters and the
    ones the tool accepts. An unknown tool or a failing handler also gives an
    "Error: ..." result rather than raising.

    Parameters:
        registry: Tool registry containing handlers
        tool_calls: Tool call dicts, typically from tool_calls(...)

    Returns:
        List of tool result message dicts with role, tool_call_id, and content
    """
    ...

def tool_outputs(tool_results: list[dict[str, Any]]) -> list[dict[str, Any]]:
    """
    Convert tool results from execute_tool_calls() into Responses API input items.

    Send them as the input of the next response_create() or response_stream()
    call, with previous_response_id set to the response that asked for the tools.

    Parameters:
        tool_results: Tool result dicts with tool_call_id and content

    Returns:
        List of function_call_output dicts with call_id and output
    """
    ...

def collect_stream(
    stream: ChatStream,
    *,
    chunk_timeout: Optional[float] = None,
    first_chunk_timeout: Optional[float] = None,
    on_event: Optional[Callable[[dict[str, Any]], Any]] = None
) -> dict[str, Any]:
    """
    Consume a ChatStream and aggregate content, reasoning, tool calls, and finish status.

    Parameters:
        stream: Stream returned by client.completion_stream()
        chunk_timeout: Per-chunk timeout in seconds
        on_event: Optional callback invoked with event dicts while chunks are processed

    Returns:
        Aggregated result dict with content, reasoning, tool_calls, finish_reason, timed_out,
        assistant_message, and error (only present when timed_out is true)

    Raises:
        MemoryError: "AI response too large..." if a stream line exceeds the
            interpreter's value or memory limit (--max-value-bytes / --memory-limit);
            also MemoryError if the aggregated result would exceed those limits
    """
    ...

def estimate_tokens(
    request: Optional[Union[str, list[dict[str, Any]], dict[str, Any]]],
    response: Optional[dict[str, Any]] = None
) -> dict[str, int]:
    """
    Estimate token counts for request messages and/or response.

    Uses a character-based heuristic (~4 characters per token) to provide
    a fast, reproducible approximation of token counts.

    Parameters:
        request: The messages sent to the AI. Can be:
            - A string (user message)
            - A list of message dicts with "role" and "content" keys
            - A completion request dict with a "messages" key
            - None to estimate only response tokens
        response: The completion response from client.completion() or client.response_create().
            Use None or omit it to estimate only request tokens.

    Returns:
        Dict with token usage estimates:
            - prompt_tokens (int): Estimated tokens in the request messages
            - completion_tokens (int): Estimated tokens in the response
            - total_tokens (int): Sum of prompt and completion tokens
    """
    ...

def cosine_similarity(a: list[float], b: list[float]) -> float:
    """
    Compute cosine similarity between two vectors.

    Returns the cosine of the angle between two vectors, ranging from -1.0 (opposite)
    to 1.0 (identical direction). 0.0 means orthogonal (no similarity).

    Primarily used to compare embedding vectors from client.embedding() to find
    semantically similar texts.

    Parameters:
        a: First vector (list of numbers)
        b: Second vector (list of numbers, same length as a)

    Returns:
        Cosine similarity score from -1.0 to 1.0

    Example:
        client = ai.Client("", api_key="sk-...")
        emb1 = client.embedding("text-embedding-3-small", "Hello world")
        emb2 = client.embedding("text-embedding-3-small", "Hi world")

        score = ai.cosine_similarity(emb1.data[0].embedding, emb2.data[0].embedding)
        print(score)  # High similarity (~0.9+)
    """
    ...
