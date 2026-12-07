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
| MLS-Bench | Build the bundled public-base Dockerfile and provision the GPU/resources in `task.toml`. Imputation and exogenous-forecast data is bundled; long-term forecast uses checksum-pinned Novix public file storage; classification and anomaly detection use the immutable Hugging Face dataset manifest. Native numerical scoring needs no judge API. |
| Frontier-Eng | Build the bundled compiler/scientific environment. SingleCell downloads checksum-pinned OpenProblems S3 datasets during construction; the other selected tasks retain their task assets in the archive. These bundles use CPU/process execution and native numerical scoring. |
| ASI-Bench | Install the bundled ASI wheel and declared Python dependencies using the Dockerfile. Task sources and native evaluation inputs are included. These selected tasks use CPU numerical evaluation and require no LLM judge API or Novix session history. |
| PostTrainBench | Provision a compatible NVIDIA GPU, model-weight access, official test data, integrity-judge credentials and the current Harbor trial's agent transcript. No previous checkpoint or retry workspace is needed. ArenaHard additionally requires the paired Responses endpoint with `gpt-6.1-sol`; integrity judges retain `gpt-5.6-terra`. Run the bundled preflight in the intended execution environment. |
| NatureBench | Build the task-specific CUDA/scientific recipe. Most selected tasks materialize bundled native assets; inverse folding downloads a pinned Hugging Face snapshot. Molecular-property and clinical tasks use checksum-pinned Novix public file staging, including separate verifier assets. Native numerical scoring needs no LLM judge API. |

For full runs, pass the unpacked task directory to your Harbor installation, select your model in the launcher and use the task’s research budget, and provision the stated resources. Platform-specific images, judge routing, secret injection, research deadlines and final handoff require compatible infrastructure.

## Contributed Harbor bundles

The 36 contributed MLS-Bench, Frontier-Eng, ASI-Bench, PostTrainBench and
NatureBench bundles each include `environment/RUNTIME_REQUIREMENTS.md`, also
copied to `/app/RUNTIME_REQUIREMENTS.md` by their Dockerfiles. That handout lists
the task's actual allocation, build/download inputs and runtime requirements.
They build from bundled public-base recipes without a cached Novix task image ID.
Public file storage and model/judge services remain external dependencies;
unpacking an archive does not test their availability or authorization.

Find their paths using `python scripts/tasks.py list-extra`, then unpack a
selected contribution with its registered path:

~~~bash
python scripts/tasks.py unpack-extra \
  "tasks/ai-for-ai-research/MLS-Bench/Imputation/task.tgz" \
  --out work --require-assets
~~~

`--require-assets` checks files declared in `assets.lock.json`. The new bundles
use their existing Docker/build downloaders and manifests; a zero external-asset
count in the catalog does not mean the runtime is offline. The native transport
scripts, rather than `tasks.py --fetch`, materialize those build-time inputs.

Harbor uploads `tests/` after the agent exits and invokes final verification
automatically. Reference scripts prepare the submission and exit; participants
should not call the final verifier during research. Verifiers default to
`/logs/verifier` and preserve explicit log-directory overrides.

For PostTrain, `bash /app/setup.sh` automatically runs the public environment
checks from `environment/`. Repeat them with `bash /app/preflight.sh` before
training; no `/tests` mount, final-model submission, integrity-judge keys or
transcript is needed. The report is `/app/methods/environment_preflight.json`.
In the configured verifier environment after model submission, run
`bash /tests/preflight.sh --mode verifier`; the standard verifier also runs this
check automatically for trained-model evaluation. It reports missing local
inputs without printing credentials and leaves no reward on infrastructure
failure. The native no-model baseline remains available without GPU/judge access
and does not establish trained-model readiness.

PostTrain is one independent run initialized from its permitted public base
model with fresh training state. It does not scan prior Novix histories or
require an earlier checkpoint, adapter or retry workspace. Integrity judges use
the current Harbor trial's `/logs/agent/trajectory.json` (ATIF), or one supported
native CLI log such as `codex.txt` or `claude-code.txt`. Other launchers can set
`PTB_AGENT_LOGS_DIR` to their current-run log mount or stage the authentic
transcript as `current-run.txt`. The bridge retains that transcript for the
native judges; missing or ambiguous evidence remains an infrastructure error.
Preflight checks presence and credential/endpoint configuration; remote
authorization/model availability and trace origin remain unverified by these
local checks. Inject credentials through the platform rather than task files.
See [PostTrain model, endpoint and credential configuration](../tasks/ai-for-ai-research/PostTrainBench/README.md).
