# AriusGPT 🤖🍕

**AghaBanafshi / آقابنفشی**

AriusGPT is an experimental, open-source Python project for observing an Android game, describing screenshots with a customizable vision-language model, and preparing safe, user-reviewed actions.

> **Current status:** starter scaffold. Aryosense-specific integration is intentionally not claimed to work yet. No public or verified Aryosense API/SDK has been confirmed. The chat connector stays disabled until you provide an official, permitted API specification.

## What is included

- Python core: configuration, screenshot input, model adapter, action planner and tests.
- Optional Qwen2.5-VL vision backend (downloaded from Hugging Face when explicitly enabled).
- GitHub Actions CI for Python tests.
- Manual Android-emulator workflow. It can optionally install an APK from a repository secret and save a screenshot artifact.
- An official-chat API adapter template. It does **not** scrape app storage, intercept traffic, read other users' private messages, or bypass app protections.
- Safe-by-default action handling: actions are only planned; automatic taps are disabled unless explicitly enabled by the owner and supported by the game/platform rules.

## Requirements

- Python 3.11+
- For screenshot analysis: install `requirements-vision.txt`; a capable GPU is recommended. CPU inference can be very slow.
- For emulator tests: GitHub Actions and the Android Emulator Runner action.
- Aryosense APK compatible with the selected emulator image. Compatibility is not guaranteed; some apps require ARM, Google Play services, hardware features, or integrity checks unavailable in a CI emulator.

## Quick start

```bash
python -m venv .venv
# Windows: .venv\\Scripts\\activate
# Linux/macOS: source .venv/bin/activate
pip install -r requirements.txt
python -m ariusgpt --help
python -m ariusgpt --demo
```

Copy `config.example.json` to `config.json` and adjust it. Never commit passwords, session cookies, API tokens, or private chat exports.

### Analyze a screenshot (optional vision dependencies)

```bash
pip install -r requirements-vision.txt
python -m ariusgpt --screenshot path/to/screenshot.png --analyze
```

The first run downloads the configured model. The default model is `Qwen/Qwen2.5-VL-3B-Instruct`. Review the model card and license before redistribution or deployment.

## GitHub Actions

### Python CI
Runs automatically on pushes and pull requests.

### Android emulator
Open **Actions → Android emulator smoke test → Run workflow**. The emulator workflow is manual because it consumes runner time and Aryosense compatibility has not yet been verified.

To optionally install your own APK:
1. Add a repository **Actions secret** named `ARYOSENSE_APK_URL` containing a direct HTTPS download URL you are authorized to use.
2. Run the workflow with `install_apk` enabled.
3. Optionally enter the app package ID in `app_package_id` to launch it.
4. The workflow uploads an emulator screenshot as an artifact.

Do not put account passwords, OTP codes, session cookies, or private chat data in workflow inputs, repository files, or logs. The emulator is temporary; it does not preserve a logged-in session between runs.

The emulator workflow uses [ReactiveCircus/android-emulator-runner](https://github.com/ReactiveCircus/android-emulator-runner). Hosted-runner acceleration and app compatibility vary; a failed emulator boot is not proof that Aryosense itself is broken.

## Aryosense integration status

No endpoint, SDK, or documented developer interface is hard-coded. Before enabling chat reading or game controls, obtain Aryosense's official documentation and verify:
- the API is intended for third-party integrations;
- the account owner has authorized the access;
- chat access is limited to messages the account is permitted to read;
- automation is allowed by the game's rules.

Set the chat adapter only to an official documented endpoint. It is disabled by default. Do not reverse engineer private endpoints, bypass access controls, or collect other players' private messages.

## Safety and privacy

- Screenshot analysis is opt-in.
- Chat integration is disabled unless configured with an official API.
- Action execution is disabled by default; the initial implementation only prints a proposed action.
- Do not use this project to spam, impersonate people, harass players, or evade platform rules.
- Keep secrets in GitHub Actions Secrets or environment variables, never in source control.

## Project layout

```text
.github/workflows/
  ci.yml
  android-emulator.yml
src/ariusgpt/
  __init__.py
  __main__.py
  cli.py
  config.py
  vision.py
  planner.py
  actions.py
  chat/
    __init__.py
    official_api.py
tests/
  test_planner.py
config.example.json
requirements.txt
requirements-vision.txt
```

## License

MIT. See [LICENSE](LICENSE). Third-party models and GitHub Actions retain their own licenses and terms.
