"use strict";
Object.defineProperty(exports, "__esModule", { value: true });
exports.runAgent = runAgent;
const cp = require("child_process");
function runAgent(projectRoot) {
    return new Promise((resolve, reject) => {
        const pythonExe = process.env.PYTHON_EXE || "python";
        const cliModule = "cli.run_agent";
        const env = {
            ...process.env,
            // AUTO_APPLY: "true", // Uncomment if you want auto-apply from extension
        };
        const child = cp.spawn(pythonExe, ["-m", cliModule], { cwd: projectRoot, env });
        let stdout = "";
        let stderr = "";
        child.stdout.on("data", (d) => {
            stdout += d.toString();
        });
        child.stderr.on("data", (d) => {
            stderr += d.toString();
        });
        child.on("error", (err) => {
            reject(err);
        });
        child.on("close", (code) => {
            if (code !== 0) {
                reject(new Error(`Agent exited with code ${code}\n${stderr}`));
                return;
            }
            const match = stdout.match(/FSM result:\s*(\{[\s\S]*\})/);
            if (match) {
                try {
                    const jsonish = match[1]
                        .replace(/'/g, '"')
                        .replace(/None/g, "null")
                        .replace(/True/g, "true")
                        .replace(/False/g, "false");
                    const parsed = JSON.parse(jsonish);
                    resolve(parsed);
                    return;
                }
                catch (e) {
                    resolve({ raw: stdout });
                    return;
                }
            }
            resolve({ raw: stdout });
        });
    });
}
