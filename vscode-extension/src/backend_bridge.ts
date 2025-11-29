import * as cp from "child_process";

export type AgentResult = Record<string, any>;

export function runAgent(projectRoot: string): Promise<AgentResult> {
  return new Promise((resolve, reject) => {
    const pythonExe: string = process.env.PYTHON_EXE || "python";
    const cliModule: string = "cli.run_agent";

    const env: NodeJS.ProcessEnv = {
      ...process.env,
      // AUTO_APPLY: "true", // Uncomment if you want auto-apply from extension
    };

    const child = cp.spawn(pythonExe, ["-m", cliModule], { cwd: projectRoot, env });

    let stdout = "";
    let stderr = "";

    child.stdout.on("data", (d: Buffer) => {
      stdout += d.toString();
    });

    child.stderr.on("data", (d: Buffer) => {
      stderr += d.toString();
    });

    child.on("error", (err: Error) => {
      reject(err);
    });

    child.on("close", (code: number) => {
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
        } catch (e) {
          resolve({ raw: stdout });
          return;
        }
      }

      resolve({ raw: stdout });
    });
  });
}
