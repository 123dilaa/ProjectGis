
import json
from pathlib import Path
from django.shortcuts import render


def gempa_terkini(request):

    file_json = (
        Path(__file__).resolve().parent
        / "data"
        / "gempaterkini.json"
    )

    data_gempa = []
    pesan_error = None

    try:
        with open(file_json, "r", encoding="utf-8") as file:
            data = json.load(file)

        data_gempa = data["Infogempa"]["gempa"]

    except FileNotFoundError:
        pesan_error = "File JSON BMKG tidak ditemukan."

    except (json.JSONDecodeError, KeyError) as e:
        pesan_error = f"Format JSON tidak sesuai: {e}"

    context = {
        "data_gempa": data_gempa,
        "jumlah_gempa": len(data_gempa),
        "pesan_error": pesan_error,
    }

    return render(
        request,
        "gempabumi/index.html",
        context
    )
