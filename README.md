# 🎻 Orchestra - AI Damage Claim Reviewer

![Python Version](https://img.shields.io/badge/python-3.8%2B-blue)
![Gemini AI](https://img.shields.io/badge/Powered%20by-Google%20GenAI-orange)
![License](https://img.shields.io/badge/license-MIT-green)

**Orchestra** is an automated, AI-powered system designed to intelligently evaluate and process damage claims. By leveraging Google's advanced **Gemini multimodal LLMs** (e.g., Gemini 3.5 Flash, Gemini 2.5 Flash Lite), the system thoroughly analyzes textual user conversations, historical claim records, strict evidence requirements, and uploaded damage images to accurately determine the validity of a damage claim.

---

## 📖 Table of Contents

- [About the Project](#about-the-project)
- [Key Features](#key-features)
- [Project Structure](#project-structure)
- [How It Works (Architecture)](#how-it-works-architecture)
- [Data Models](#data-models)
- [Example Output](#example-output)
- [Prerequisites](#prerequisites)
- [Installation](#installation)
- [Usage](#usage)

---

## 🎯 About the Project

Processing damage claims manually is time-consuming, expensive, and prone to human error. Orchestra acts as an autonomous **Level 1 Support & Triage** system. It streamlines the insurance or return workflow by employing multimodal AI as an expert claim reviewer. 

Instead of just looking at pictures, Orchestra contextually cross-references the user's story with the visible evidence and their past behavior to detect fraud, contradictions, or validate honest claims instantly.

### 🌟 Key Features
- **Multimodal Evaluation:** Combines NLP (textual user claims/history) with Computer Vision (image analysis).
- **Fraud & Risk Detection:** Evaluates user history flags to dynamically adjust risk scores and flag claims for manual review.
- **Dynamic Fallbacks:** Incorporates retry mechanisms and model fallbacks for API rate limits (HTTP 429).
- **Structured Output:** Forces the LLM to return strictly typed JSON for easy database ingestion and downstream automation.

---

## 📂 Project Structure

```text
orchestra/
│
├── claims/                      # Data Directory
│   ├── claims.csv               # Primary claims data (user interactions & image paths)
│   ├── evidence_requirements.csv# Rulesets specifying minimum required evidence per object
│   ├── user_history.csv         # Risk profiling: past claims, flags, and account standing
│   ├── sample_claims.csv        # Example dataset for local testing
│   ├── images/                  # Directory storing raw user-uploaded images (.jpg, .png)
│   └── output.csv               # Generated results containing AI verdicts
│
├── code/                        # Source Code Directory
│   ├── main.py                  # Core orchestrator script (LLM prompting, image loading)
│   ├── create_submission.py     # Packaging script to zip code for deployments/HackerRank
│   └── requirements.txt         # Python dependency list
│
├── test_models.py               # Utility to ping Google GenAI and verify model availability
└── test_older_models.py         # Utility for testing backwards compatibility with older LLMs
```

---

## 🧠 How It Works (Architecture)

1. **Context Aggregation (`main.py`)**: The script joins three datasets on `user_id`:
   - The current claim conversation.
   - The user's historical risk profile.
   - The specific evidence standards for the claimed object (e.g., "A windshield claim requires at least 2 clear photos from different angles").
2. **Visual Ingestion**: Images referenced in the claim are loaded using the `Pillow` library and formatted for the Gemini API.
3. **Multimodal Prompting**: An expert prompt is constructed, instructing the AI to act as a claims adjuster. It explicitly commands the model to ignore textual instructions hidden inside images (preventing prompt injection) and focus solely on visible damage.
4. **AI Generation**: The Gemini model parses the text and images simultaneously. It verifies if the visual damage (e.g., a dented rear bumper) matches the user's textual claim.
5. **JSON Extraction**: The response is strictly enforced as a JSON schema, parsed, and exported directly into an `output.csv` dataframe.

---

## 📊 Data Models

### 1. Evidence Requirements
Defines what makes a claim valid. For instance, a claim object like `rear_bumper` might have a rule enforcing "1 close-up photo of the scratch and 1 zoomed-out photo showing the license plate".

### 2. User History
Profiles users to assign risk. A user with a `history_flags` value of "frequent_returns" might trigger a closer inspection or a `manual_review_required` output from the AI.

---

## 📄 Example Output

The AI outputs a highly structured assessment for every single claim. Here is an example of what the model evaluates and writes to `output.csv`:

```json
{
  "evidence_standard_met": true,
  "evidence_standard_met_reason": "2 clear images provided showing the damage and the entire object.",
  "risk_flags": "none",
  "issue_type": "dent",
  "object_part": "rear_bumper",
  "claim_status": "supported",
  "claim_status_justification": "The user claims a dent on the rear bumper, which is clearly visible in img_1 and img_2. The damage is consistent with the story.",
  "supporting_image_ids": "img_1;img_2",
  "valid_image": true,
  "severity": "medium"
}
```

If the claim does not match the image (e.g., user claims a broken screen but uploads a picture of a dog), the `claim_status` will be marked as `contradicted`, and `risk_flags` will be updated to `manual_review_required`.

---

## ⚙️ Prerequisites

- **Python 3.8+**
- A valid **Google Gemini API Key** (Accessible via Google AI Studio)

---

## 🛠️ Installation

1. **Clone or download** this repository to your local machine.
2. **Navigate** to the project directory:
   ```bash
   cd orchestra
   ```
3. **Install dependencies** using `pip`:
   ```bash
   pip install -r code/requirements.txt
   ```
   *Dependencies include: `pandas`, `google-genai`, `pillow`, `pillow-avif-plugin`*

---

## 🚀 Usage

### 1. Configure the API Key
Currently, the API key is hardcoded in the scripts for development purposes. You must ensure your API key is correctly set in:
- `code/main.py` (Line 13)
- `test_models.py` (Line 4)

*(Note: In a production environment, it is highly recommended to migrate this to environment variables, e.g., `os.environ.get("GEMINI_API_KEY")`).*

### 2. Run Model Tests (Optional)
To verify your API key is working and to check the latency/availability of the Gemini models, run:
```bash
python test_models.py
```

### 3. Process the Claims
To run the main evaluation engine and process all pending claims located in `claims.csv`:
```bash
python code/main.py
```
*The script will output progress to the console. If the API hits rate limits (HTTP 429), the orchestrator will automatically sleep and retry the claim.*

### 4. Create a Submission Zip
If you need to submit the source code for an assignment or HackerRank challenge, run the packaging script:
```bash
python code/create_submission.py
```
This generates a `code.zip` file containing everything inside the `code/` folder, ready for upload.

---

*Built with ❤️ utilizing Google's Generative AI.*
