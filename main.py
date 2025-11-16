from js import document

subjects = ("Science", "Math", "English", "Filipino", "ICT", "PE")

def calculate_gwa(event):
    first = document.getElementById("first").value
    last = document.getElementById("last").value
    name = first + " " + last

    grades = [
        int(document.getElementById("science").value or 0),
        int(document.getElementById("math").value or 0),
        int(document.getElementById("english").value or 0),
        int(document.getElementById("filipino").value or 0),
        int(document.getElementById("ict").value or 0),
        int(document.getElementById("pe").value or 0),
    ]

    summary_list = [f"{subjects[i]}: {grades[i]}" for i in range(len(subjects))]
    gwa = round(sum(grades) / len(grades))

    out = document.getElementById("output")
    out.style.display = "block"

    final_text = f"Name: {name}<br><br>" + "<br>".join(summary_list)
    final_text += f"<div class='gwa-box'>Your GWA is: {gwa}</div>"

    out.innerHTML = final_text


document.getElementById("calcBtn").addEventListener("click", calculate_gwa)

