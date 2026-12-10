# Demo walkthrough

Complete the [quick start](../README.md#quick-start) to install the dependencies and configure B2. Then run `make demo`. Use `make demo SCALE=large` to run six batches with larger payloads. Both scales use the same verification and cleanup steps.

1. **Choose and check the destination.** Everything the demo writes goes under `<prefix>`, including its trailing slash. By default it uses `b2-far-region-bulk-ingest/<nonce>/` with a fresh random nonce. To choose an empty prefix yourself, run `make demo PREFIX="<prefix>"`. The demo stops before generating files or uploading if the prefix contains object versions, delete markers or unfinished multipart uploads.
2. **Generate and stage the batches.** The demo creates deterministic telemetry and lidar files beneath `.local/demo/<prefix-sha256>/<scale>/` across three sites. A local link shaper applies latency, a bandwidth cap and connection drops to the rclone transfers. Each batch starts by writing a checksum manifest to `<prefix>ingest/manifests/<site>/<batch>/manifest.json` in B2.
3. **Interrupt and rerun.** rclone copies files to `<prefix>ingest/landing/<site>/<batch>/`. The demo interrupts every default batch and two randomly selected large batches. It checks that the interrupted report is incomplete and that the verified marker is absent, then reruns the same ingest command. Files that landed before the interruption retain their ETag and version ID.
4. **Verify and publish the marker.** `rclone check` and an independent boto3 comparison confirm that the destination matches the manifest. The wrapper saves the verified report as `<prefix>ingest/reports/<site>/<batch>.json`, then writes `<prefix>ingest/reports/<site>/<batch>.verified`. The demo checks that each expected landing key has exactly one stored version and prints a transfer report with counts, attempts and retries.
5. **Read back and clean up.** The demo downloads the largest multipart payload and checks its bytes and SHA-256 against the source and manifest. It aborts unfinished uploads for the exact keys it wrote and normally deletes the versions for those keys. Local input files and logs remain available. The demo saves evidence in `.local/verify/demo-evidence.json` or `.local/verify/demo-evidence-large.json` and ends a successful run with one line in this format.

   ```text
   B2_ROUNDTRIP ok key=<prefix>ingest/landing/<site>/<batch>/lidar/sweep-NNNN.bin bytes=<n> sha256=<64 lowercase hex>
   ```

To keep objects for inspection, load your B2 settings into the environment and run `uv run python -m app.demo --prefix "<prefix>" --keep`. The prefix must be empty at the start of the run. The flag overrides `PREFIX` from the environment. When you're finished, remove the retained objects using tooling scoped to that prefix.
