{
  "cells": [
    {
      "cell_type": "markdown",
      "id": "2e9c35da",
      "metadata": {
        "id": "2e9c35da"
      },
      "source": [
        "\n",
        "# Capstone Smoke Tests: UMLS & RxNorm/RxClass APIs\n",
        "\n",
        "This notebook contains **copy‑run** tests for the terminology services used in your EHR Ambient Clinical Documentation capstone:\n",
        "\n",
        "- **UMLS REST API** (concept search, crosswalks, definitions, relations)\n",
        "- **RxNorm API** (RXCUI lookups, drug products, NDC lookup)\n",
        "- **RxClass API** (drug classes by RXCUI and class members)\n",
        "\n",
        "Each section includes **multiple code blocks** per logic step so you can run and inspect outputs incrementally.\n",
        "\n",
        "> **Note:** These calls hit public NIH/NLM services. You will need an active internet connection and (for UMLS) an API key bound to your UTS account.\n"
      ]
    },
    {
      "cell_type": "markdown",
      "id": "f55b15cc",
      "metadata": {
        "id": "f55b15cc"
      },
      "source": [
        "\n",
        "## 0) Environment Setup\n",
        "\n",
        "1. Install requirements:\n",
        "```bash\n",
        "pip install requests python-dotenv\n",
        "```\n",
        "2. Create a `.env` file in the same folder and set:\n",
        "obtain API Key from https://uts.nlm.nih.gov/uts/profile?_gl=1*1ytitiq*_ga*ODg2Mjk4ODc1LjE3NTk4Mzk0ODI.*_ga_P1FPTH9PL4*czE3NTk4Mzk0ODEkbzEkZzEkdDE3NTk4NDAwOTEkajYwJGwwJGgw*_ga_7147EPK006*czE3NTk4Mzk0ODIkbzEkZzEkdDE3NTk4NDAwOTEkajYwJGwwJGgw\n",
        "```\n",
        "UMLS_API_KEY=your_api_key_here\n",
        "```\n",
        "3. Restart the kernel after setting the environment variable.\n"
      ]
    },
    {
      "cell_type": "code",
      "source": [
        "!pip install requests python-dotenv --quiet"
      ],
      "metadata": {
        "id": "texlX0Z4o0ov"
      },
      "id": "texlX0Z4o0ov",
      "execution_count": 1,
      "outputs": []
    },
    {
      "cell_type": "markdown",
      "id": "a90bb01d",
      "metadata": {
        "id": "a90bb01d"
      },
      "source": [
        "## 1) Common Imports & Helpers"
      ]
    },
    {
      "cell_type": "code",
      "execution_count": 5,
      "id": "0a5cd97b",
      "metadata": {
        "id": "0a5cd97b"
      },
      "outputs": [],
      "source": [
        "\n",
        "import os, json, requests\n",
        "os.environ['UMLS_API_KEY']=''\n",
        "from dotenv import load_dotenv\n",
        "\n",
        "load_dotenv()\n",
        "\n",
        "def pretty(obj, max_chars=1500):\n",
        "    s = json.dumps(obj, indent=2, ensure_ascii=False)\n",
        "    return s if len(s) <= max_chars else s[:max_chars] + \"\\n... [truncated] ...\"\n"
      ]
    },
    {
      "cell_type": "markdown",
      "id": "98f6ab95",
      "metadata": {
        "id": "98f6ab95"
      },
      "source": [
        "\n",
        "---\n",
        "## 2) UMLS REST API Smoke Tests\n",
        "\n",
        "We will exercise:\n",
        "- **Search**: free‑text → candidate CUIs\n",
        "- **Crosswalk**: map **source identifiers** (e.g., ICD‑10‑CM) → CUI\n",
        "- **Definitions**: retrieve definitions for a concept\n",
        "- **Relations**: retrieve NLM‑asserted relations for context/RAG hops\n",
        "\n",
        "**Base**: `https://uts-ws.nlm.nih.gov/rest`  \n",
        "We'll use `version=\"current\"` so you always hit the latest UMLS release.\n"
      ]
    },
    {
      "cell_type": "markdown",
      "id": "9304e28a",
      "metadata": {
        "id": "9304e28a"
      },
      "source": [
        "### 2.1 Configure UMLS Client"
      ]
    },
    {
      "cell_type": "code",
      "execution_count": null,
      "id": "5465fb59",
      "metadata": {
        "id": "5465fb59"
      },
      "outputs": [],
      "source": [
        "\n",
        "UMLS_API_KEY = os.getenv(\"UMLS_API_KEY\")\n",
        "assert UMLS_API_KEY, \"Please set UMLS_API_KEY in environment (e.g., via .env).\"\n",
        "\n",
        "UMLS_BASE = \"https://uts-ws.nlm.nih.gov/rest\"\n",
        "UMLS_VERSION = \"current\"\n",
        "\n",
        "def umls_get(path, params=None):\n",
        "    params = dict(params or {})\n",
        "    params[\"apiKey\"] = UMLS_API_KEY\n",
        "    url = f\"{UMLS_BASE}/{path.lstrip('/')}\"\n",
        "    r = requests.get(url, params=params, timeout=30)\n",
        "    r.raise_for_status()\n",
        "    return r.json()\n"
      ]
    },
    {
      "cell_type": "markdown",
      "id": "f5bee292",
      "metadata": {
        "id": "f5bee292"
      },
      "source": [
        "### 2.2 Free‑text Search → Candidate CUIs"
      ]
    },
    {
      "cell_type": "code",
      "execution_count": null,
      "id": "c3fb2851",
      "metadata": {
        "id": "c3fb2851"
      },
      "outputs": [],
      "source": [
        "\n",
        "queries = [\n",
        "    \"chest pain\",               # common presenting complaint (ambient transcript)\n",
        "    \"type 2 diabetes mellitus\", # common chronic condition\n",
        "    \"acute otitis media\"        # common primary‑care diagnosis\n",
        "]\n",
        "\n",
        "for q in queries:\n",
        "    resp = umls_get(f\"search/{UMLS_VERSION}\", {\"string\": q, \"searchType\": \"words\", \"pageNumber\": 1})\n",
        "    print(f\"\\n=== SEARCH: {q} ===\")\n",
        "    print(pretty(resp))\n"
      ]
    },
    {
      "cell_type": "markdown",
      "id": "461c5149",
      "metadata": {
        "id": "461c5149"
      },
      "source": [
        "### 2.3 Crosswalk ICD‑10‑CM → CUI"
      ]
    },
    {
      "cell_type": "code",
      "execution_count": null,
      "id": "7ae82804",
      "metadata": {
        "id": "7ae82804"
      },
      "outputs": [],
      "source": [
        "\n",
        "icd10cm_samples = [\"E11.9\",  # Type 2 diabetes mellitus without complications\n",
        "                   \"J45.909\" # Unspecified asthma, uncomplicated\n",
        "                  ]\n",
        "\n",
        "crosswalk_results = {}\n",
        "for code in icd10cm_samples:\n",
        "    data = umls_get(f\"crosswalk/{UMLS_VERSION}/source/ICD10CM/{code}\")\n",
        "    crosswalk_results[code] = data\n",
        "    print(f\"\\n=== CROSSWALK ICD10CM {code} → CUIs ===\")\n",
        "    print(pretty(data))\n",
        "\n",
        "# Grab one CUI for follow‑on calls (fallback if list empty)\n",
        "selected_cui = None\n",
        "for code, data in crosswalk_results.items():\n",
        "    try:\n",
        "        selected_cui = data[\"result\"][0][\"ui\"]\n",
        "        break\n",
        "    except Exception:\n",
        "        continue\n",
        "\n",
        "print(\"\\nSelected CUI:\", selected_cui)\n"
      ]
    },
    {
      "cell_type": "markdown",
      "id": "97d5dd34",
      "metadata": {
        "id": "97d5dd34"
      },
      "source": [
        "### 2.4 Definitions for a Selected CUI"
      ]
    },
    {
      "cell_type": "code",
      "execution_count": null,
      "id": "1e5e1eab",
      "metadata": {
        "id": "1e5e1eab"
      },
      "outputs": [],
      "source": [
        "\n",
        "if selected_cui:\n",
        "    defs = umls_get(f\"content/{UMLS_VERSION}/CUI/{selected_cui}/definitions\")\n",
        "    print(f\"Definitions for {selected_cui}:\")\n",
        "    print(pretty(defs))\n",
        "else:\n",
        "    print(\"No CUI selected from crosswalk results; skip definitions demo.\")\n"
      ]
    },
    {
      "cell_type": "markdown",
      "id": "822749e1",
      "metadata": {
        "id": "822749e1"
      },
      "source": [
        "### 2.5 Relations for a Selected CUI"
      ]
    },
    {
      "cell_type": "code",
      "execution_count": null,
      "id": "d0f725eb",
      "metadata": {
        "id": "d0f725eb"
      },
      "outputs": [],
      "source": [
        "\n",
        "if selected_cui:\n",
        "    rels = umls_get(f\"content/{UMLS_VERSION}/CUI/{selected_cui}/relations\")\n",
        "    print(f\"Relations for {selected_cui}:\")\n",
        "    print(pretty(rels))\n",
        "else:\n",
        "    print(\"No CUI selected from crosswalk results; skip relations demo.\")\n"
      ]
    },
    {
      "cell_type": "markdown",
      "id": "7cb3c99e",
      "metadata": {
        "id": "7cb3c99e"
      },
      "source": [
        "\n",
        "---\n",
        "## 3) RxNorm API Smoke Tests\n",
        "\n",
        "We will exercise:\n",
        "- **Name → RXCUI** lookups for normalization\n",
        "- **Drugs endpoint** to explore products/strengths\n",
        "- **NDC status** to show packaging/code mapping\n",
        "\n",
        "**Base**: `https://rxnav.nlm.nih.gov/REST`\n"
      ]
    },
    {
      "cell_type": "markdown",
      "id": "8e5247f6",
      "metadata": {
        "id": "8e5247f6"
      },
      "source": [
        "### 3.1 Configure RxNorm Client"
      ]
    },
    {
      "cell_type": "code",
      "execution_count": 2,
      "id": "5068ea81",
      "metadata": {
        "id": "5068ea81"
      },
      "outputs": [],
      "source": [
        "\n",
        "RXNAV = \"https://rxnav.nlm.nih.gov/REST\"\n",
        "\n",
        "def rx_get(path, params=None):\n",
        "    url = f\"{RXNAV.rstrip('/')}/{path.lstrip('/')}\"\n",
        "    r = requests.get(url, params=params or {}, timeout=30)\n",
        "    r.raise_for_status()\n",
        "    return r.json()\n"
      ]
    },
    {
      "cell_type": "markdown",
      "id": "28d40c6b",
      "metadata": {
        "id": "28d40c6b"
      },
      "source": [
        "### 3.2 Ingredient/Brand → RXCUI"
      ]
    },
    {
      "cell_type": "code",
      "execution_count": 7,
      "id": "ae9ff9cd",
      "metadata": {
        "colab": {
          "base_uri": "https://localhost:8080/"
        },
        "id": "ae9ff9cd",
        "outputId": "ab5d6a39-250d-4cb8-e51a-38a5945ac537"
      },
      "outputs": [
        {
          "output_type": "stream",
          "name": "stdout",
          "text": [
            "metformin → RXCUI: 6809\n",
            "amoxicillin → RXCUI: 723\n",
            "Glucophage → RXCUI: 151827\n"
          ]
        }
      ],
      "source": [
        "\n",
        "names = [\n",
        "    \"metformin\",   # common diabetes medication\n",
        "    \"amoxicillin\", # antibiotic\n",
        "    \"Glucophage\"   # brand name for metformin\n",
        "]\n",
        "\n",
        "rxcuis = {}\n",
        "for name in names:\n",
        "    data = rx_get(\"rxcui.json\", {\"name\": name})\n",
        "    rxcui = (data.get(\"idGroup\", {}) or {}).get(\"rxnormId\", [None])[0]\n",
        "    rxcuis[name] = rxcui\n",
        "    print(f\"{name} → RXCUI: {rxcui}\")\n"
      ]
    },
    {
      "cell_type": "markdown",
      "id": "0cb3abc6",
      "metadata": {
        "id": "0cb3abc6"
      },
      "source": [
        "### 3.3 Products/Strengths for an Ingredient (drugs.json)"
      ]
    },
    {
      "cell_type": "code",
      "execution_count": 8,
      "id": "45cac10a",
      "metadata": {
        "colab": {
          "base_uri": "https://localhost:8080/"
        },
        "id": "45cac10a",
        "outputId": "539277c7-fab1-40cf-975f-e7f03a3a68b2"
      },
      "outputs": [
        {
          "output_type": "stream",
          "name": "stdout",
          "text": [
            "{\n",
            "  \"drugGroup\": {\n",
            "    \"name\": null,\n",
            "    \"conceptGroup\": [\n",
            "      {\n",
            "        \"tty\": \"BPCK\"\n",
            "      },\n",
            "      {\n",
            "        \"tty\": \"GPCK\"\n",
            "      },\n",
            "      {\n",
            "        \"tty\": \"SBD\",\n",
            "        \"conceptProperties\": [\n",
            "          {\n",
            "            \"rxcui\": \"1043567\",\n",
            "            \"name\": \"24 HR metformin hydrochloride 1000 MG / saxagliptin 2.5 MG Extended Release Oral Tablet [Kombiglyze]\",\n",
            "            \"synonym\": \"Kombiglyze 2.5/1000 24 HR Extended Release Oral Tablet\",\n",
            "            \"tty\": \"SBD\",\n",
            "            \"language\": \"ENG\",\n",
            "            \"suppress\": \"N\",\n",
            "            \"umlscui\": \"\"\n",
            "          },\n",
            "          {\n",
            "            \"rxcui\": \"1043574\",\n",
            "            \"name\": \"24 HR metformin hydrochloride 1000 MG / saxagliptin 5 MG Extended Release Oral Tablet [Kombiglyze]\",\n",
            "            \"synonym\": \"Kombiglyze 5/1000 24 HR Extended Release Oral Tablet\",\n",
            "            \"tty\": \"SBD\",\n",
            "            \"language\": \"ENG\",\n",
            "            \"suppress\": \"N\",\n",
            "            \"umlscui\": \"\"\n",
            "          },\n",
            "          {\n",
            "            \"rxcui\": \"1043582\",\n",
            "            \"name\": \"24 HR metformin hydrochloride 500 MG / saxagliptin 5 MG Extended Release Oral Tablet [Kombiglyze]\",\n",
            "            \"synonym\": \"Kombiglyze 5/500 24 HR Extended Release Oral Tablet\",\n",
            "            \"tty\": \"SBD\",\n",
            "            \"language\": \"ENG\",\n",
            "            \"suppress\": \"N\",\n",
            "            \"umlscui\": \"\"\n",
            "          },\n",
            "          {\n",
            "            \"rxcui\": \"1243026\",\n",
            "            \"name\": \"linagliptin 2.5 MG / metformin hydrochloride 1000 MG Oral Tablet [Jentadueto]\",\n",
            "            \"synonym\": \"Jentadueto 2.5/1000 O\n",
            "... [truncated] ...\n"
          ]
        }
      ],
      "source": [
        "\n",
        "# Use metformin as exemplar\n",
        "metformin_info = rx_get(\"drugs.json\", {\"name\": \"metformin\"})\n",
        "print(pretty(metformin_info))\n"
      ]
    },
    {
      "cell_type": "markdown",
      "id": "66db41df",
      "metadata": {
        "id": "66db41df"
      },
      "source": [
        "### 3.4 NDC Status from an RXCUI"
      ]
    },
    {
      "cell_type": "markdown",
      "source": [
        "#### From an ingredient name (or RXCUI) → pick an SCD/SBD RXCUI"
      ],
      "metadata": {
        "id": "gBOiO0bjs_nb"
      },
      "id": "gBOiO0bjs_nb"
    },
    {
      "cell_type": "code",
      "source": [
        "# Pick an ingredient name you heard in the transcript\n",
        "ingredient_name = \"metformin\"   # try also: \"amoxicillin\", \"lisinopril\"\n",
        "\n",
        "# Step A: list drug concepts for the ingredient\n",
        "drugs = rx_get(\"drugs.json\", {\"name\": ingredient_name})\n",
        "\n",
        "# Step B: filter for SCD/SBD concepts (those can have NDCs)\n",
        "def collect_scd_sbd(concept_groups):\n",
        "    scd_sbd = []\n",
        "    for grp in (concept_groups or []):\n",
        "        props = grp.get(\"conceptProperties\") or []\n",
        "        for p in props:\n",
        "            if p.get(\"tty\") in {\"SCD\", \"SBD\"}:\n",
        "                scd_sbd.append({\"name\": p.get(\"name\"),\n",
        "                                \"rxcui\": p.get(\"rxcui\"),\n",
        "                                \"tty\": p.get(\"tty\")})\n",
        "    return scd_sbd\n",
        "\n",
        "concept_groups = (drugs.get(\"drugGroup\") or {}).get(\"conceptGroup\")\n",
        "scd_sbd_list = collect_scd_sbd(concept_groups)\n",
        "print(f\"Found {len(scd_sbd_list)} SCD/SBD concepts for '{ingredient_name}'. Showing first 5:\")\n",
        "for row in scd_sbd_list[:5]:\n",
        "    print(row)\n",
        "\n",
        "# pick one SCD/SBD to continue (choose first for demo)\n",
        "scd_or_sbd = scd_sbd_list[0] if scd_sbd_list else None\n",
        "scd_sbd_rxcui = scd_or_sbd[\"rxcui\"] if scd_or_sbd else None\n",
        "print(\"Chosen SCD/SBD RXCUI:\", scd_sbd_rxcui, \"|\", scd_or_sbd)\n"
      ],
      "metadata": {
        "colab": {
          "base_uri": "https://localhost:8080/"
        },
        "id": "kg9sxA0Pssfp",
        "outputId": "42287314-1958-40b2-f49a-2693d5160358"
      },
      "id": "kg9sxA0Pssfp",
      "execution_count": 17,
      "outputs": [
        {
          "output_type": "stream",
          "name": "stdout",
          "text": [
            "Found 137 SCD/SBD concepts for 'metformin'. Showing first 5:\n",
            "{'name': '24 HR metformin hydrochloride 1000 MG / saxagliptin 2.5 MG Extended Release Oral Tablet [Kombiglyze]', 'rxcui': '1043567', 'tty': 'SBD'}\n",
            "{'name': '24 HR metformin hydrochloride 1000 MG / saxagliptin 5 MG Extended Release Oral Tablet [Kombiglyze]', 'rxcui': '1043574', 'tty': 'SBD'}\n",
            "{'name': '24 HR metformin hydrochloride 500 MG / saxagliptin 5 MG Extended Release Oral Tablet [Kombiglyze]', 'rxcui': '1043582', 'tty': 'SBD'}\n",
            "{'name': 'linagliptin 2.5 MG / metformin hydrochloride 1000 MG Oral Tablet [Jentadueto]', 'rxcui': '1243026', 'tty': 'SBD'}\n",
            "{'name': 'linagliptin 2.5 MG / metformin hydrochloride 500 MG Oral Tablet [Jentadueto]', 'rxcui': '1243033', 'tty': 'SBD'}\n",
            "Chosen SCD/SBD RXCUI: 1043567 | {'name': '24 HR metformin hydrochloride 1000 MG / saxagliptin 2.5 MG Extended Release Oral Tablet [Kombiglyze]', 'rxcui': '1043567', 'tty': 'SBD'}\n"
          ]
        }
      ]
    },
    {
      "cell_type": "markdown",
      "source": [
        "#### Get active NDCs for the chosen SCD/SBD RXCUI (and fall back to historical if needed)"
      ],
      "metadata": {
        "id": "UMLA_N7itC3U"
      },
      "id": "UMLA_N7itC3U"
    },
    {
      "cell_type": "code",
      "source": [
        "if scd_sbd_rxcui:\n",
        "    # Active NDCs attached to this clinical/branded drug concept\n",
        "    ndcs_resp = rx_get(f\"rxcui/{scd_sbd_rxcui}/ndcs.json\")\n",
        "    ndc_list = ((ndcs_resp.get(\"ndcGroup\") or {}).get(\"ndcList\") or {}).get(\"ndc\", [])\n",
        "    print(f\"Active NDCs for RXCUI {scd_sbd_rxcui}: {len(ndc_list)}\")\n",
        "    print(ndc_list[:20])\n",
        "\n",
        "    # If none are active, fetch historical/all NDCs for troubleshooting/completeness\n",
        "    if not ndc_list:\n",
        "        hist = rx_get(f\"rxcui/{scd_sbd_rxcui}/allhistoricalndcs.json\", {\"history\": 2})\n",
        "        # history=2 → ever associated with this concept or any obsolete concept remapped into it\n",
        "        print(\"Historical/Remapped NDCs (history=2):\")\n",
        "        print(pretty(hist))\n",
        "else:\n",
        "    print(\"No SCD/SBD concept found; try a different ingredient or brand.\")\n"
      ],
      "metadata": {
        "colab": {
          "base_uri": "https://localhost:8080/"
        },
        "id": "LRarP94sst6S",
        "outputId": "f3eb5bc4-1795-4caf-8dab-84c43708be1b"
      },
      "id": "LRarP94sst6S",
      "execution_count": 18,
      "outputs": [
        {
          "output_type": "stream",
          "name": "stdout",
          "text": [
            "Active NDCs for RXCUI 1043567: 2\n",
            "['00310612560', '00310612592']\n"
          ]
        }
      ]
    },
    {
      "cell_type": "markdown",
      "id": "6403de85",
      "metadata": {
        "id": "6403de85"
      },
      "source": [
        "\n",
        "---\n",
        "## 4) RxClass API Smoke Tests\n",
        "\n",
        "We will exercise:\n",
        "- **Class by RXCUI** (e.g., ATC class for metformin)\n",
        "- **Class members** for a chosen class ID\n",
        "\n",
        "**Base**: `https://rxnav.nlm.nih.gov/REST` (same host; different API family)\n"
      ]
    },
    {
      "cell_type": "markdown",
      "id": "f35e93dd",
      "metadata": {
        "id": "f35e93dd"
      },
      "source": [
        "### 4.1 Helper to query RxClass endpoints"
      ]
    },
    {
      "cell_type": "code",
      "execution_count": 27,
      "id": "b02a47b3",
      "metadata": {
        "id": "b02a47b3"
      },
      "outputs": [],
      "source": [
        "\n",
        "def rxclass_get(path, params=None):\n",
        "    # RxClass lives under /REST but with api-RxClass.* endpoints documented\n",
        "    url = f\"{RXNAV.rstrip('/')}/{path.lstrip('/')}\"\n",
        "    r = requests.get(url, params=params or {}, timeout=30)\n",
        "    r.raise_for_status()\n",
        "    return r.json()\n"
      ]
    },
    {
      "cell_type": "markdown",
      "id": "ee798267",
      "metadata": {
        "id": "ee798267"
      },
      "source": [
        "### 4.2 Drug Classes for an RXCUI (ClassByRxcui)"
      ]
    },
    {
      "cell_type": "code",
      "source": [
        "# Correct: RxClass endpoint + params\n",
        "if met_rxcui:\n",
        "    params = {\n",
        "        \"rxcui\": met_rxcui,\n",
        "        # Optional filter to a source, e.g. ATC or EPC:\n",
        "        # \"relaSource\": \"ATC\",\n",
        "        # \"relas\": \"has_ATC_class\"  # optional; filters further\n",
        "    }\n",
        "    classes = rxclass_get(\"rxclass/class/byRxcui.json\", params)\n",
        "    print(pretty(classes))\n",
        "else:\n",
        "    print(\"No metformin RXCUI to query classes; skipping.\")\n"
      ],
      "metadata": {
        "colab": {
          "base_uri": "https://localhost:8080/"
        },
        "id": "8CtzJMOvx5Sz",
        "outputId": "516801e1-b43d-4372-947c-531f5365d8c1"
      },
      "id": "8CtzJMOvx5Sz",
      "execution_count": 28,
      "outputs": [
        {
          "output_type": "stream",
          "name": "stdout",
          "text": [
            "{\n",
            "  \"rxclassDrugInfoList\": {\n",
            "    \"rxclassDrugInfo\": [\n",
            "      {\n",
            "        \"minConcept\": {\n",
            "          \"rxcui\": \"105152\",\n",
            "          \"name\": \"amoxicillin 60 MG/ML Oral Suspension\",\n",
            "          \"tty\": \"SCD\"\n",
            "        },\n",
            "        \"rxclassMinConceptItem\": {\n",
            "          \"classId\": \"AM111\",\n",
            "          \"className\": \"PENICILLINS,AMINO DERIVATIVES\",\n",
            "          \"classType\": \"VA\"\n",
            "        },\n",
            "        \"rela\": \"has_VAClass_extended\",\n",
            "        \"relaSource\": \"VA\"\n",
            "      },\n",
            "      {\n",
            "        \"minConcept\": {\n",
            "          \"rxcui\": \"105152\",\n",
            "          \"name\": \"amoxicillin 60 MG/ML Oral Suspension\",\n",
            "          \"tty\": \"SCD\"\n",
            "        },\n",
            "        \"rxclassMinConceptItem\": {\n",
            "          \"classId\": \"J01CA\",\n",
            "          \"className\": \"Penicillins with extended spectrum\",\n",
            "          \"classType\": \"ATC1-4\"\n",
            "        },\n",
            "        \"rela\": \"\",\n",
            "        \"relaSource\": \"ATCPROD\"\n",
            "      },\n",
            "      {\n",
            "        \"minConcept\": {\n",
            "          \"rxcui\": \"1291986\",\n",
            "          \"name\": \"{4 (amoxicillin 500 MG Oral Capsule) / 2 (clarithromycin 500 MG Oral Tablet) / 2 (omeprazole 20 MG Delayed Release Oral Capsule) } Pack\",\n",
            "          \"tty\": \"GPCK\"\n",
            "        },\n",
            "        \"rxclassMinConceptItem\": {\n",
            "          \"classId\": \"A02BC\",\n",
            "          \"className\": \"Proton pump inhibitors\",\n",
            "          \"classType\": \"ATC1-4\"\n",
            "        },\n",
            "        \"rela\": \"\",\n",
            "        \"relaSource\": \"ATCPROD\"\n",
            "      },\n",
            "      {\n",
            "        \"minConcept\": {\n",
            "          \"rxcui\": \"1291986\",\n",
            "          \"name\": \"{4 (amoxicillin 500 MG Oral Capsule) / 2 (clarithromycin 500 MG Oral Tablet) / 2 (omeprazole 20 MG Delayed Release Oral C\n",
            "... [truncated] ...\n"
          ]
        }
      ]
    },
    {
      "cell_type": "markdown",
      "id": "9d810a6c",
      "metadata": {
        "id": "9d810a6c"
      },
      "source": [
        "### 4.3 Members of a Drug Class (getClassMembers)"
      ]
    },
    {
      "cell_type": "code",
      "source": [
        "# Helper: extract a classId from the byRxcui result (prefer ATC if present)\n",
        "def pick_class_id(result, preferred_sources=(\"ATC\",\"EPC\",\"VA\")):\n",
        "    infos = ((result or {}).get(\"rxclassdata\", {}) or {}).get(\"rxclassDrugInfoList\", {}) or {}\n",
        "    items = infos.get(\"rxclassDrugInfo\", []) if isinstance(infos, dict) else []\n",
        "    for src in preferred_sources:\n",
        "        for it in items:\n",
        "            mc = it.get(\"rxclassMinConceptItem\") or {}\n",
        "            if (it.get(\"relaSource\") == src) and mc.get(\"classId\"):\n",
        "                return mc[\"classId\"], src, mc.get(\"className\")\n",
        "    # fallback: first one\n",
        "    if items:\n",
        "        mc = items[0].get(\"rxclassMinConceptItem\") or {}\n",
        "        return mc.get(\"classId\"), items[0].get(\"relaSource\"), mc.get(\"className\")\n",
        "    return None, None, None\n",
        "\n",
        "class_id, class_source, class_name = pick_class_id(classes)\n",
        "print(\"Picked class:\", class_id, \"| source:\", class_source, \"| name:\", class_name)\n",
        "\n",
        "if class_id and class_source:\n",
        "    # RxClass classMembers requires classId + relaSource; add ttys to control member types if you want\n",
        "    members = rxclass_get(\"rxclass/classMembers.json\",\n",
        "                          {\"classId\": class_id, \"relaSource\": class_source, \"trans\": 0})\n",
        "    print(pretty(members))\n",
        "else:\n",
        "    print(\"Could not pick a valid classId/relaSource from previous output.\")\n"
      ],
      "metadata": {
        "colab": {
          "base_uri": "https://localhost:8080/"
        },
        "id": "ChQwdbv7x8z1",
        "outputId": "f822e80b-0693-4662-eca4-e93902a19204"
      },
      "id": "ChQwdbv7x8z1",
      "execution_count": 29,
      "outputs": [
        {
          "output_type": "stream",
          "name": "stdout",
          "text": [
            "Picked class: None | source: None | name: None\n",
            "Could not pick a valid classId/relaSource from previous output.\n"
          ]
        }
      ]
    },
    {
      "cell_type": "markdown",
      "id": "7a0d1bb2",
      "metadata": {
        "id": "7a0d1bb2"
      },
      "source": [
        "\n",
        "---\n",
        "## 5) Operational Notes\n",
        "\n",
        "- UMLS endpoints accept `version=\"current\"` to target the latest release. Always **log release dates** in your app to ensure reproducibility.\n",
        "- Cache RxNorm/RxClass lookups to reduce latency and respect rate limits. Handle `HTTP 429` by backing off.\n",
        "- **DDI notice**: RxNav’s **drug–drug interaction API was discontinued on Jan 2, 2024**. For DDI, consider licensing (e.g., DrugBank) or alternative authoritative lists (e.g., ONC high‑priority interactions).\n",
        "\n",
        "## 6) References (Docs)\n",
        "\n",
        "- UMLS REST API Home & Endpoints  \n",
        "  - https://documentation.uts.nlm.nih.gov/rest/home.html  \n",
        "  - https://documentation.uts.nlm.nih.gov/rest/search/  \n",
        "  - https://documentation.uts.nlm.nih.gov/rest/authentication.html\n",
        "- RxNorm & RxClass APIs  \n",
        "  - https://lhncbc.nlm.nih.gov/RxNav/APIs/RxNormAPIs.html  \n",
        "  - https://lhncbc.nlm.nih.gov/RxNav/APIs/RxClassAPIs.html  \n",
        "  - RxClass getClassMembers: https://lhncbc.nlm.nih.gov/RxNav/APIs/api-RxClass.getClassMembers.html\n",
        "- RxNav Apps / Local deployment (optional)  \n",
        "  - RxNav‑in‑a‑Box: https://lhncbc.nlm.nih.gov/RxNav/applications/RxNav-in-a-Box.html\n",
        "- DDI discontinuation  \n",
        "  - RxNav FAQ: https://lhncbc.nlm.nih.gov/RxNav/information/FAQs.html\n"
      ]
    }
  ],
  "metadata": {
    "colab": {
      "provenance": []
    },
    "language_info": {
      "name": "python"
    },
    "kernelspec": {
      "name": "python3",
      "display_name": "Python 3"
    }
  },
  "nbformat": 4,
  "nbformat_minor": 5
}