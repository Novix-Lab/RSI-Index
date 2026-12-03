# Running a released task

Use Python 3.11 or later in the repository root. Each study question has one `.tgz` named for its title in the paper. Colons in filenames are written as spaced hyphens. Look up a question by its study ID, paper title or previous release name. Choose the research model in your launcher. Each archive contains a single Harbor layout. The unpack command restores the slug expected by the historical adapter and refuses to overwrite an existing output directory.

~~~bash
python scripts/tasks.py verify
python scripts/tasks.py list --bench FIB
python scripts/tasks.py show OPT-01
python scripts/tasks.py unpack OPT-01 --out work --require-assets
python scripts/smoke.py --full
~~~

The smoke command creates its own empty workspace, initializes the submission directory, writes a one-vertex candidate, performs a public self-check, captures its answers, and invokes the original scorer. All five instances must complete. Temporary files are removed after execution.

## External assets

`assets.lock.json` lists each omitted file's relative destination, exact byte length and SHA-256. Add `--fetch` to download available pinned public sources. For access-controlled assets, pass a directory that contains the authorized files at their listed paths or named by digest. Use `--require-assets` before scheduling a run.

~~~bash
python scripts/tasks.py unpack KBV-01 --out work --fetch --require-assets
python scripts/tasks.py unpack OPT-08 --out work --asset-dir /path/to/authorized-assets --require-assets
~~~

Unpacking without `--require-assets` permits inspection of a partial workspace. The command reports the number of outstanding files. A complete in-archive inventory is only one prerequisite for execution.

## Runtime dependencies

| Suite | Additional requirements |
|---|---|
| OPT | Historical local ML packs expect the matching held-out split to be mounted read-only at `/opt-ml-private`. Each question retains its original split and metric. The small OPT-01 demonstration requires only Python. |
| TB2 | Install the task's declared environment. Some tasks have separately obtained binaries, datasets or persistent guest state. Inspect each Dockerfile and asset lock. |
| TBS | Use the indicated CPU and memory. Follow the selected task’s declared verification setup and supply its task data. |
| KBV | A compatible NVIDIA GPU, CUDA and task-matched KernelBench verifier are required. Older local packs mount the verifier tree at `/opt/kernel_bench_verified`. Early sealed-verifier packages also require the original authorized verifier assets. |
| FIB | Supply the matching workloads, FlashInfer-Bench runtime and a supported NVIDIA GPU. This release retains the original correctness gate and timing baseline. |
| PB | Provide the compatible PaperBench base image and judge backend. Where the package catalog lists `rsi-index/runtime:df3d8191fb02bee6`, tag the locally provisioned equivalent image with that name. Supply dataset access through the sandbox environment's `HF_TOKEN` when needed. No user token is distributed. |

For full runs, pass the unpacked task directory to your Harbor installation, select your model in the launcher and use the task’s research budget, and provision the stated resources. Platform-specific images, judge routing, secret injection, research deadlines and final handoff require compatible infrastructure.
