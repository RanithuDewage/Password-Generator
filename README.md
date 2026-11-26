<div align="center">

<!-- Animated Header Banner -->
<img src="https://capsule-render.vercel.app/api?type=waving&color=0:0F2027,50:203A43,100:2C5364&height=220&section=header&text=Password%20Generator%20%26%20Analyzer&fontSize=42&fontColor=00F5D4&fontAlignY=38&desc=Cryptographically%20Thoughtful%20CLI%20Tool%20with%20Shannon%20Entropy%20Analysis&descAlignY=60&descSize=16&animation=fadeIn" width="100%" alt="Password Generator Banner" />

<!-- Animated Typing SVG -->
<a href="https://github.com/RanithuDewage/Password-Generator">
  <img src="https://readme-typing-svg.demolab.com?font=Fira+Code&weight=600&size=22&duration=3000&pause=1000&color=00F5D4&center=true&vCenter=true&multiline=false&width=650&lines=Generate+Strong+%26+Unpredictable+Passwords;Guaranteed+Character+Category+Inclusion;Real-Time+Shannon+Entropy+Strength+Scoring;Zero+External+Dependencies+%E2%80%A2+Pure+Python+3" alt="Typing SVG" />
</a>

<br/>

<!-- Badges -->
<p>
  <img src="https://img.shields.io/badge/Python-3.x-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python 3.x" />
  <img src="https://img.shields.io/badge/Dependencies-None%20(Stdlib)-00C853?style=for-the-badge&logo=checkmarx&logoColor=white" alt="Zero Dependencies" />
  <img src="https://img.shields.io/badge/Interface-Interactive%20CLI-FF6F00?style=for-the-badge&logo=gnometerminal&logoColor=white" alt="Interactive CLI" />
  <img src="https://img.shields.io/badge/Security-Entropy%20Verified-8E24AA?style=for-the-badge&logo=shield&logoColor=white" alt="Entropy Verified" />
</p>

</div>

---

## 📌 Project Overview

**Custom Password Generator & Strength Analyzer** is a lightweight, zero-dependency Python CLI application designed to generate customizable, high-entropy passwords while mathematically evaluating their resistance against brute-force attacks.

Built as **Task 1 (Password Generator)** for the **Auspify Internship Program**, this project goes beyond naive random string generation by solving the *category-exclusion flaw* and integrating a **Shannon Information Entropy** analyzer to quantify password strength in bits.

---

## 🧠 Problem Analysis & Algorithm Design

### ❌ The Naive Generation Flaw
When building a password generator by simply concatenating character sets and calling `random.choice()`, shorter passwords (e.g., 6–8 characters) face a statistical risk of **completely omitting** one or more requested character types (such as digits or symbols).

### ✅ The Guaranteed-Inclusion Approach
This application solves the issue using a 3-stage pipeline:
1. **Guaranteed Seed Selection:** Picks **at least one character** from every character category enabled by the user (`A-Z`, `a-z`, `0-9`, symbols).
2. **Pool Expansion:** Fills the remaining length (`length - mandatory_count`) randomly from the combined active character pool.
3. **Position Randomization:** Applies `random.shuffle()` to eliminate any predictable ordering of the guaranteed characters.

```mermaid
flowchart TD
    A([Start CLI]) --> B[Configure Character Sets<br/>Upper / Lower / Digits / Symbols]
    B --> C{At least 1 type<br/>selected?}
    C -- No --> B
    C -- Yes --> D[Set Length & Batch Count]
    D --> E[Pick 1 Mandatory Char<br/>per Selected Category]
    E --> F[Fill Remaining Length<br/>from Combined Pool]
    F --> G[Shuffle Characters<br/>to Remove Pattern Bias]
    G --> H[Calculate Entropy<br/>E = L × log2 R]
    H --> I[Display Passwords &<br/>Strength Rating]
    I --> J{Save to<br/>saved_passwords.txt?}
    J -- Yes --> K[Append Locally<br/>Gitignored]
    J -- No --> L{Generate Another<br/>Batch?}
    K --> L
    L -- Yes --> B
    L -- No --> M([Exit Safely])
```

---

## 📐 Mathematical Strength Analysis (Information Entropy)

Rather than relying on superficial length checks, the analyzer computes **Information Entropy ($E$)** in bits:

$$E = L \times \log_2(R)$$

Where:
* **$L$** = Password length
* **$R$** = Total size of the active character pool (up to **88** characters: `26` uppercase + `26` lowercase + `10` digits + `26` symbols)
* **$2^E$** = Total possible combinations an attacker would have to search

### 📊 Strength Classification Thresholds

| Entropy Range (Bits) | Strength Label | Security Assessment |
| :--- | :--- | :--- |
| `< 35 bits` | 🔴 **Weak** | Easy to crack — avoid for real accounts |
| `35 – 59 bits` | 🟡 **Moderate** | Acceptable only for low-risk / basic accounts |
| `60 – 79 bits` | 🟢 **Strong** | Good protection for important accounts |
| `>= 80 bits` | 🟣 **Very Strong** | Highly secure against brute-force attacks |

---

## ✨ Key Features

- **🎛️ Granular Character Control:** Independently toggle Uppercase (`A-Z`), Lowercase (`a-z`), Numbers (`0-9`), and Symbols (`!@#$%^&*()-_=+[]{}|;:,.<>?`).
- **🛡️ Guaranteed Category Inclusion:** Every selected character type is mathematically guaranteed to appear at least once.
- **📦 Batch Generation:** Generate between `1` and `50` passwords in a single run, with continuous session looping.
- **📈 Real-Time Entropy Scoring:** Displays exact entropy in bits alongside a human-readable strength tier for each generated password.
- **✅ Robust Input Validation:** Gracefully handles non-numeric inputs, out-of-range lengths (`min 4` or `selected_types_count` up to `100`), and empty character selections without crashing.
- **💾 Optional Local Export:** Save generated batches to `saved_passwords.txt` (excluded from Git via `.gitignore` to protect sensitive output).
- **⚡ Zero External Dependencies:** Uses only Python's built-in standard libraries (`random`, `string`, `math`).

---

## 📁 Project Structure

```text
Password-Generator/
├── password_generator.py   # Main CLI application & entropy analyzer
├── README.md               # Project documentation
└── .gitignore              # Protects saved_passwords.txt, .env, and cache files
```

---

## 🚀 Getting Started

### Prerequisites
* **Python 3.x** installed on your machine.

### Installation & Usage

1. **Clone the repository:**
   ```bash
   git clone https://github.com/RanithuDewage/Password-Generator.git
   cd Password-Generator
   ```

2. **Run the application:**
   ```bash
   python password_generator.py
   ```

3. **Follow the interactive prompts** to choose your character types, password length, and batch size.

---

## 💻 Sample CLI Output

```text
=======================================================
         CUSTOM PASSWORD GENERATOR & ANALYZER        
=======================================================

--- Step 1: Password Configuration ---
Include Uppercase letters (A-Z)? (y/n): y
Include Lowercase letters (a-z)? (y/n): y
Include Numbers (0-9)? (y/n): y
Include Symbols (!@#$...)? (y/n): y

Enter password length (min 4, recommended 12+): 14
How many passwords do you want to generate? (1-50): 3

-------------------------------------------------------
Generating 3 password(s) of length 14...
-------------------------------------------------------
   1. k8#vP9!mQ2@xLz
      -> Strength: Very Strong (Highly secure) (Entropy: 90.43 bits)
   2. 4$nB7&wR1*zYpK
      -> Strength: Very Strong (Highly secure) (Entropy: 90.43 bits)
   3. T3@jM8#cW5^fQa
      -> Strength: Very Strong (Highly secure) (Entropy: 90.43 bits)
-------------------------------------------------------

Do you want to save these passwords to a text file? (y/n): n

Would you like to generate another set of passwords? (y/n): n

Thank you for using the Password Generator. Stay safe online!
```

---

## 🔒 Security & Privacy Note

* If you choose to save generated passwords, they are written locally to `saved_passwords.txt`.
* This repository includes a `.gitignore` file that explicitly ignores `saved_passwords.txt` and `*.txt` files so plaintext passwords are **never** accidentally committed or pushed to GitHub.

---

<div align="center">

**Built by [Ranithu Dewage](https://github.com/RanithuDewage)** • *Auspify Internship Program*

<img src="https://capsule-render.vercel.app/api?type=waving&color=0:2C5364,50:203A43,100:0F2027&height=100&section=footer" width="100%" alt="Footer Wave" />

</div>
