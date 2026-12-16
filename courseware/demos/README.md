# Demos

The instructor's four demos run on the **Court Docket Service**, a Python FastAPI service that tracks court matters, docket entries, and the response deadlines court rules set. The labs use the Case Law Research Service instead.

## How each demo is organized

Each module has one demo, run in Visual Studio Code ([VS Code](#glossary)) just before the module's lab:

```
NN-slug/
├── README.md     # the VS Code version: concept, the demo trail, fallbacks
├── README-CLI.md # the Copilot CLI version: the same trail in the terminal
├── start/        # the Court Docket Service where the demo begins
├── live/         # a copy of start/, where the demo runs
├── completed/    # the service where the demo ends
└── assets/       # (Demo 02) the examples to paste
```

Each demo has two versions that start and end in the same folders: `README.md` is the VS Code trail and `README-CLI.md` is the Copilot command-line interface ([CLI](#glossary)) trail. The instructor can perform either version, or both. The CLI trail runs `copilot` in a second terminal in the demo's `live` folder, so it needs the Copilot CLI installed and your organization's **Copilot CLI** policy. Students who follow a demo choose a version, as they do for each lab.

Each demo starts from the service as the team has it, so the demos are independent of one another. They run from the class zip, with no git.

## When a demo step goes wrong

- Each demo's README lists fallbacks under *If Copilot does something different*.
- For any file Copilot got wrong, open the same file in `completed/` and paste its content into `live/`.
- To reset a `live/` folder, delete it in File Explorer, copy that demo's `live` folder out of the class zip (opened in File Explorer, or extracted to a separate folder) into its place, and set it up again as in *Following along*. Don't extract the zip over `$HOME\copilot-class`: it would replace your lab work.

## Following along

You can follow a demo in class or repeat it afterward in that demo's `live` folder from your class files.

1. In VS Code, use **File > Open Folder** to open the demo's `live` folder, for example `$HOME\copilot-class\demos\01-up-and-running\live`, and trust it. Don't open `$HOME\copilot-class` or a folder above `live`: Copilot would read the `completed` folders.
2. Open a terminal (**Terminal > New Terminal**) and set up the folder once. If `py` isn't available, use `python -m venv .venv`.

   ```powershell
   py -m venv .venv
   ```

   ```powershell
   .venv\Scripts\python -m pip install -r requirements.txt
   ```

3. Run the tests to check the setup:

   ```powershell
   .venv\Scripts\python -m pytest -q
   ```

   **Expected:** every test passes.

4. Follow the version's README from its *Demo trail*. For the CLI trail, open a second terminal in the same folder, run `copilot`, trust the folder, and sign in with `/login` if asked.

   ```powershell
   copilot
   ```

   Run the lab commands in the first terminal.

5. To try the service's endpoints, start it and open `http://127.0.0.1:8000/docs` in a browser:

   ```powershell
   .venv\Scripts\python -m fastapi dev src/dockets/main.py
   ```

Steps that use Agent, a custom agent, or a Model Context Protocol ([MCP](#glossary)) server work only where your organization allows agent mode or MCP servers; where it doesn't, compare with the same files in the demo's `completed` folder.

## The demos

| # | Demo | Module | Versions | Activity |
|---|---|---|---|---|
| 01 | Up and Running with Copilot | 1 | [VS Code](01-up-and-running/README.md) · [Copilot CLI](01-up-and-running/README-CLI.md) | [Activity 01](../activities/01-explore-and-extend-the-service/) |
| 02 | Structured Prompts | 2 | [VS Code](02-structured-prompts/README.md) · [Copilot CLI](02-structured-prompts/README-CLI.md) | [Activity 02](../activities/02-build-a-feature-with-structured-prompts/) |
| 03 | Tests and Docs | 3 | [VS Code](03-tests-and-docs/README.md) · [Copilot CLI](03-tests-and-docs/README-CLI.md) | [Activity 03](../activities/03-test-the-service-with-pytest/) |
| 04 | Customizing Copilot | 4 | [VS Code](04-customizing-copilot/README.md) · [Copilot CLI](04-customizing-copilot/README-CLI.md) | [Activity 04](../activities/04-customize-copilot-for-the-project/) |

## Related

- [Activities](../activities/): the labs, on the Case Law Research Service
- [Documentation](../docs/): the concepts behind each demo
- [Slides](../slides/): the course deck; each module ends with its demo and lab

## Glossary

- **CLI** (command-line interface): a program used by typing commands in a terminal, such as the GitHub Copilot CLI (`copilot`).
- **MCP** (Model Context Protocol): an open protocol that lets an AI tool call external tools and read external data through servers.
- **VS Code** (Visual Studio Code): Microsoft's code editor, where GitHub Copilot runs in this course's labs.
