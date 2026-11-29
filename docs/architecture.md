# Architecture

## Application boundaries

A modular Python application owns production orchestration. Channel YAML describes brand-specific behavior. Each run validates its channel configuration and records the configuration version, stage status, inputs and outputs. CLI commands, future workers and any MCP tools call the same application services. Codex skills support contributors and have no role in production orchestration.

The planned stages are topic discovery, educational drafting, script and storyboard, voice and visuals, editing and rendering, subtitles, QA, approval, scheduling, publishing and analytics. Record artifacts by stage so retries can reuse completed output. Validate contracts through automated tests with local fixtures and test providers.

Define provider interfaces for language models, voice, images and video. Use API adapters and standard MCP interfaces where they fit verified provider and access requirements. Scope provider credentials by deployment and channel as appropriate. Inject secrets through the environment or a secret manager. Keep secrets out of YAML, artifacts and logs.

## Content registry

Assign stable unique content IDs and video IDs. One content item can have multiple video versions or variants. Record each video's originating content ID, channel, artifact identity and production history. Associate approvals, publishing attempts, remote post IDs and performance metrics with the relevant video and destination.

Check for duplicate topics and scripts within each channel before production. Start with normalized topic and script comparisons. Record possible duplicates for review and preserve an explicit record when repetition is editorially intentional.

## Brand consistency

Keep visual identity and approved reusable assets under the channel's brand directory. Reference versioned character guidance, voice profiles, video templates, subtitle styles and editorial guidelines from channel configuration as they are introduced. Carry asset and profile versions into production records so reviewers can reproduce the selected look and voice.

## Content rights and quality

Record asset source, provenance, license, permitted use and required attribution. Record authorization for cloned voices before use. Review originality and document findings and resolutions. Check each destination's requirements against verified platform guidance before enabling its adapter, including AI-generated content disclosure where required. Record platform-specific checks and applicable disclosures for each publishing destination.

HalloMinute QA checks German accuracy, CEFR fit, the clarity of English explanations, pronunciation, subtitle accuracy and timing, and brand adherence. Reviewers should be able to trace each release to its source assets and QA findings.

## Operational controls

Require human approval of the exact video, caption, destination account and schedule. Material changes invalidate prior approval. Validate approval at the application publishing boundary regardless of caller. Record attempts and reconcile ambiguous results before retrying to avoid duplicate posts.

Reserve estimated provider charges against configured budgets before paid calls and reconcile actual charges afterward. Make reservation and release safe across retries and concurrent runs. Log structured channel, content, video and run IDs with recoverable errors and payment outcomes.

Start with local execution and persistent records. Test throughput, isolation and recovery with representative workloads for 50–100 brands before introducing shared storage, queues or workers.