## What's Changed
* Add architectural design document for PerfectIO by @auvipy in https://github.com/auvipy/PerfectIO/pull/1
* Add Step 1: Task Model and Structured Concurrency Semantics by @auvipy in https://github.com/auvipy/PerfectIO/pull/2
* Add Step 2: Cancellation Scopes and Exception Propagation by @auvipy in https://github.com/auvipy/PerfectIO/pull/3
* Add CEP-003: Runtime Context and Kernel Architecture by @auvipy in https://github.com/auvipy/PerfectIO/pull/6
* Add PerfectIO Semantic Reference Matrix by @auvipy in https://github.com/auvipy/PerfectIO/pull/8
* Step1: Revise Task Model and Concurrency Semantics document by @auvipy in https://github.com/auvipy/PerfectIO/pull/4
* Revise CEP-002 to include deadlines and enhanced semantics by @auvipy in https://github.com/auvipy/PerfectIO/pull/5
* Revise CEP-003 for runtime context and engine architecture by @auvipy in https://github.com/auvipy/PerfectIO/pull/7
* Update README with detailed project description by @auvipy in https://github.com/auvipy/PerfectIO/pull/15
* PerfectIO combines familiar structured-concurrency semantics with an independently designed execution architecture. by @auvipy in https://github.com/auvipy/PerfectIO/pull/14
* Revise task model and concurrency semantics documentation by @auvipy in https://github.com/auvipy/PerfectIO/pull/12
* Update 3.Runtime_Context_and_Kernel_Architecture.md by @auvipy in https://github.com/auvipy/PerfectIO/pull/13
* Add CEP-004 for PerfectIO Public API and Architecture by @auvipy in https://github.com/auvipy/PerfectIO/pull/9
* Revise CEP-002 document for clarity and structure by @auvipy in https://github.com/auvipy/PerfectIO/pull/11
* CEP-003: PerfectIO Independent Runtime, Kernel, Scheduler and I/O Arc… by @auvipy in https://github.com/auvipy/PerfectIO/pull/16
* Update Python versions in workflow configuration by @auvipy in https://github.com/auvipy/PerfectIO/pull/19
* added first proof of concept code for perfectIO by @auvipy in https://github.com/auvipy/PerfectIO/pull/17
* Kernel by @auvipy in https://github.com/auvipy/PerfectIO/pull/18
* Fix stale method and attribute names in ready-queue and TCB tests by @kernelshard in https://github.com/auvipy/PerfectIO/pull/20
* Clean up leftover merge conflict markers in README by @kernelshard in https://github.com/auvipy/PerfectIO/pull/21
* Remove tracked .DS_Store files and ignore them in .gitignore by @kernelshard in https://github.com/auvipy/PerfectIO/pull/24
* Define Cancelled in _core and re-export from _cancellation by @kernelshard in https://github.com/auvipy/PerfectIO/pull/23
* Rewrite README with architecture overview, quick start, and docs links by @kernelshard in https://github.com/auvipy/PerfectIO/pull/26
* Use pytest.raises(FrozenInstanceError) in TaskInfo immutability test by @kernelshard in https://github.com/auvipy/PerfectIO/pull/29
* Add per-PR Memray report and visual flamegraph artifact to memory workflow by @kernelshard in https://github.com/auvipy/PerfectIO/pull/32
* Use closed _noop coroutines and public imports in unit tests by @kernelshard in https://github.com/auvipy/PerfectIO/pull/31
* Move TCB allowed transitions to module-level constant by @kernelshard in https://github.com/auvipy/PerfectIO/pull/27
* feat(scheduler): add Scheduler Protocol and decouple Kernel (#28) by @kernelshard in https://github.com/auvipy/PerfectIO/pull/34
* refactor(kernel): move task.queued and RUNNABLE guards into Kernel (#33) by @kernelshard in https://github.com/auvipy/PerfectIO/pull/36
* Document runtime execution context and immediate operations by @auvipy in https://github.com/auvipy/PerfectIO/pull/37
* ci(memory): skip memory checks on doc-only changes by @kernelshard in https://github.com/auvipy/PerfectIO/pull/40
* refactor(kernel): simplify _step context entry and prune finished tasks (#35) by @kernelshard in https://github.com/auvipy/PerfectIO/pull/38
* feat(kernel): add WaitRegistration, wait, and reschedule (#39) by @kernelshard in https://github.com/auvipy/PerfectIO/pull/41

## New Contributors
* @auvipy made their first contribution in https://github.com/auvipy/PerfectIO/pull/1
* @kernelshard made their first contribution in https://github.com/auvipy/PerfectIO/pull/20

**Full Changelog**: https://github.com/auvipy/PerfectIO/commits/0.0.1a1
