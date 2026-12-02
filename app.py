from flask import Flask, render_template_string, request, jsonify
import requests

app = Flask(__name__)

LANGUAGES = {
    "en": "English",
    "mr": "Marathi",
    "hi": "Hindi",
    "fr": "French",
    "es": "Spanish",
    "de": "German",
    "it": "Italian",
    "ja": "Japanese",
    "zh-CN": "Chinese",
    "ar": "Arabic",
    "bn": "Bengali",
    "ur": "Urdu",
    "ko": "Korean",
    "ta": "Tamil",
    "te": "Telugu",
    "gu": "Gujarati",
    "pa": "Punjabi"
}

HTML = """
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>CodeAlpha | AI Language Translator</title>

<style>
* {
    box-sizing: border-box;
    margin: 0;
    padding: 0;
}

body {
    font-family: Arial, sans-serif;
    background: #0b1020;
    color: white;
    min-height: 100vh;
    padding: 25px;
}

.container {
    max-width: 950px;
    margin: 35px auto;
}

.header {
    text-align: center;
    margin-bottom: 30px;
}

.logo {
    color: #48a8ff;
    font-size: 15px;
    letter-spacing: 4px;
    font-weight: bold;
}

h1 {
    font-size: 34px;
    margin: 14px 0;
}

.subtitle {
    color: #aab5ca;
    font-size: 15px;
}

.translator {
    background: #151e33;
    border: 1px solid #263653;
    border-radius: 18px;
    padding: 25px;
}

.languages {
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 15px;
    margin-bottom: 18px;
}

label {
    display: block;
    color: #aab5ca;
    margin-bottom: 9px;
    font-size: 14px;
}

select, textarea {
    width: 100%;
    background: #0d1629;
    color: white;
    border: 1px solid #34445f;
    border-radius: 10px;
    padding: 14px;
    font-size: 15px;
    outline: none;
}

select:focus, textarea:focus {
    border-color: #369cff;
}

textarea {
    height: 175px;
    resize: vertical;
    line-height: 1.6;
}

.output {
    background: #0d1629;
    border: 1px solid #34445f;
    border-radius: 10px;
    min-height: 175px;
    padding: 15px;
    line-height: 1.7;
    color: #e4ecff;
    overflow-wrap: anywhere;
}

.actions {
    display: flex;
    gap: 12px;
    margin-top: 20px;
    flex-wrap: wrap;
}

button {
    border: none;
    padding: 13px 22px;
    border-radius: 9px;
    font-size: 15px;
    font-weight: bold;
    cursor: pointer;
}

.translate {
    background: #168cff;
    color: white;
    flex: 1;
}

.secondary {
    background: #263653;
    color: white;
}

button:hover {
    opacity: 0.85;
}

button:disabled {
    opacity: 0.5;
    cursor: wait;
}

.status {
    color: #aab5ca;
    margin-top: 16px;
    font-size: 14px;
    min-height: 20px;
}

.footer {
    text-align: center;
    color: #7f8da8;
    margin-top: 25px;
    font-size: 13px;
}

@media(max-width: 600px) {
    body { padding: 12px; }
    h1 { font-size: 27px; }
    .languages { grid-template-columns: 1fr; }
    .translator { padding: 17px; }
}
</style>
</head>

<body>
<div class="container">

    <div class="header">
        <div class="logo">CODEALPHA AI INTERNSHIP</div>
        <h1>🌐 Language Translator</h1>
        <p class="subtitle">
            Translate text between multiple languages instantly
        </p>
    </div>

    <div class="translator">

        <div class="languages">
            <div>
                <label>Translate From</label>
                <select id="source">
                    {% for code, name in languages.items() %}
                    <option value="{{ code }}"
                    {% if code == 'en' %}selected{% endif %}>
                        {{ name }}
                    </option>
                    {% endfor %}
                </select>
            </div>

            <div>
                <label>Translate To</label>
                <select id="target">
                    {% for code, name in languages.items() %}
                    <option value="{{ code }}"
                    {% if code == 'mr' %}selected{% endif %}>
                        {{ name }}
                    </option>
                    {% endfor %}
                </select>
            </div>
        </div>

        <label>Enter Your Text</label>
        <textarea id="inputText"
        maxlength="450"
        placeholder="Type your text here..."></textarea>

        <div class="actions">
            <button class="translate" id="translateBtn"
            onclick="translateText()">Translate Now</button>
            <button class="secondary" onclick="clearText()">Clear</button>
        </div>

        <p class="status" id="status">Ready to translate.</p>

        <div style="margin-top:25px;">
            <label>Translated Result</label>
            <div class="output" id="result">
                Your translation will appear here...
            </div>
        </div>

        <div class="actions">
            <button class="secondary" onclick="copyResult()">
                📋 Copy Translation
            </button>
        </div>

    </div>

    <div class="footer">
        CodeAlpha Artificial Intelligence Internship | Task 1
    </div>

</div>

<script>
async function translateText() {
    const text = document.getElementById("inputText").value.trim();
    const source = document.getElementById("source").value;
    const target = document.getElementById("target").value;
    const status = document.getElementById("status");
    const result = document.getElementById("result");
    const button = document.getElementById("translateBtn");

    if (!text) {
        status.textContent = "Please enter some text first.";
        return;
    }

    if (source === target) {
        status.textContent = "Please select two different languages.";
        return;
    }

    button.disabled = true;
    status.textContent = "Translating... Please wait.";
    result.textContent = "";

    try {
        const response = await fetch("/translate", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({
                text: text,
                source: source,
                target: target
            })
        });

        const data = await response.json();

        if (!response.ok) {
            throw new Error(data.error || "Translation failed.");
        }

        result.textContent = data.translation;
        status.textContent = "Translation completed successfully!";

    } catch (error) {
        result.textContent = "Translation could not be completed.";
        status.textContent = error.message;
    }

    button.disabled = false;
}

function clearText() {
    document.getElementById("inputText").value = "";
    document.getElementById("result").textContent =
        "Your translation will appear here...";
    document.getElementById("status").textContent = "Ready to translate.";
}

async function copyResult() {
    const text = document.getElementById("result").textContent;

    if (!text || text === "Your translation will appear here...") {
        document.getElementById("status").textContent =
            "Nothing to copy yet.";
        return;
    }

    try {
        await navigator.clipboard.writeText(text);
        document.getElementById("status").textContent =
            "Translation copied successfully!";
    } catch (error) {
        document.getElementById("status").textContent =
            "Copy failed. Please copy the text manually.";
    }
}
</script>

</body>
</html>
"""


@app.route("/")
def home():
    return render_template_string(HTML, languages=LANGUAGES)


@app.route("/translate", methods=["POST"])
def translate():
    data = request.get_json(silent=True) or {}

    text = data.get("text", "").strip()
    source = data.get("source", "")
    target = data.get("target", "")

    if not text:
        return jsonify({"error": "Please enter text."}), 400

    if len(text) > 450:
        return jsonify({"error": "Text must be under 450 characters."}), 400

    if source not in LANGUAGES or target not in LANGUAGES:
        return jsonify({"error": "Invalid language selected."}), 400

    if source == target:
        return jsonify({"error": "Select two different languages."}), 400

    try:
        api_url = "https://api.mymemory.translated.net/get"

        response = requests.get(
            api_url,
            params={
                "q": text,
                "langpair": f"{source}|{target}"
            },
            timeout=20
        )

        response.raise_for_status()
        result = response.json()

        if result.get("responseStatus") != 200:
            return jsonify({
                "error": result.get(
                    "responseDetails",
                    "Translation service error."
                )
            }), 502

        translated_text = result.get(
            "responseData", {}
        ).get("translatedText", "")

        if not translated_text:
            return jsonify({"error": "No translation received."}), 502

        return jsonify({"translation": translated_text})

    except requests.exceptions.Timeout:
        return jsonify({
            "error": "Translation service timed out. Try again."
        }), 504

    except requests.exceptions.RequestException:
        return jsonify({
            "error": "Could not connect to translation service. Check internet."
        }), 502

    except ValueError:
        return jsonify({
            "error": "Invalid response from translation service."
        }), 502


if __name__ == "__main__":
    app.run(debug=True)