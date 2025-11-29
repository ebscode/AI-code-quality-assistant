"use strict";
Object.defineProperty(exports, "__esModule", { value: true });
exports.activate = activate;
exports.deactivate = deactivate;
const vscode = require("vscode");
const backend_bridge_1 = require("./backend_bridge");
function activate(context) {
    const runAgentCmd = vscode.commands.registerCommand("codeQualityAssistant.runAgent", async () => {
        try {
            const workspaceFolders = vscode.workspace.workspaceFolders;
            if (!workspaceFolders?.length) {
                vscode.window.showErrorMessage("Open your project folder first.");
                return;
            }
            const projectRoot = workspaceFolders[0].uri.fsPath;
            vscode.window.setStatusBarMessage("Running Code Quality Assistant…", 2000);
            const result = await (0, backend_bridge_1.runAgent)(projectRoot);
            const panel = vscode.window.createWebviewPanel("codeQualityAssistantResult", "Code Quality Assistant Result", vscode.ViewColumn.Beside, { enableScripts: true });
            panel.webview.html = renderResultHtml(result);
        }
        catch (err) {
            vscode.window.showErrorMessage(`Agent error: ${err.message || err.toString()}`);
        }
    });
    const applyBestPatchCmd = vscode.commands.registerCommand("codeQualityAssistant.applyBestPatch", async () => {
        try {
            const editor = vscode.window.activeTextEditor;
            if (!editor) {
                vscode.window.showErrorMessage("Open a Python file to apply a patch.");
                return;
            }
            const document = editor.document;
            const projectRoot = vscode.workspace.workspaceFolders?.[0]?.uri.fsPath;
            if (!projectRoot) {
                vscode.window.showErrorMessage("Open your project folder first.");
                return;
            }
            const result = await (0, backend_bridge_1.runAgent)(projectRoot);
            const best = result?.best_patch?.patched_code;
            if (!best || typeof best !== "string") {
                vscode.window.showWarningMessage("No validated best patch found.");
                return;
            }
            const fullRange = new vscode.Range(document.positionAt(0), document.positionAt(document.getText().length));
            await editor.edit((editBuilder) => {
                editBuilder.replace(fullRange, best);
            });
            vscode.window.showInformationMessage("Applied best patch to the current file.");
        }
        catch (err) {
            vscode.window.showErrorMessage(`Apply error: ${err.message || err.toString()}`);
        }
    });
    context.subscriptions.push(runAgentCmd, applyBestPatchCmd);
}
function deactivate() { }
function renderResultHtml(result) {
    const origin = result?.best_patch?.patched_code_origin ||
        result?.patched_code_origin ||
        "unknown";
    const issues = result?.issues ? JSON.stringify(result.issues, null, 2) : "No issues";
    const candidates = result?.candidates ? JSON.stringify(result.candidates, null, 2) : "[]";
    const validation = result?.validation ? JSON.stringify(result.validation, null, 2) : "{}";
    return `
  <!doctype html>
  <html>
    <head>
      <meta charset="utf-8" />
      <style>
        body { font-family: ui-sans-serif, system-ui; padding: 16px; }
        pre { background: #111; color: #eee; padding: 12px; border-radius: 8px; overflow-x: auto; }
        h2 { margin-top: 24px; }
        code { white-space: pre-wrap; }
      </style>
    </head>
    <body>
      <h1>Code Quality Assistant</h1>
      <p><strong>Patch origin:</strong> ${origin}</p>

      <h2>Issues</h2>
      <pre><code>${issues}</code></pre>

      <h2>Candidates</h2>
      <pre><code>${candidates}</code></pre>

      <h2>Validation</h2>
      <pre><code>${validation}</code></pre>
    </body>
  </html>
  `;
}
