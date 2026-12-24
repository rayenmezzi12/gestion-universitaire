def create_student(name, email, phone=None):
    """Crée un étudiant et normalise ses champs texte."""
    if not name or not name.strip():
        raise ValueError("Le nom est obligatoire.")
    if not email or not email.strip():
        raise ValueError("L'adresse e-mail est obligatoire.")

    normalized_email = email.strip().lower()
    if "@" not in normalized_email:
        raise ValueError("L'adresse e-mail est invalide.")

    normalized_phone = phone.strip() if phone and phone.strip() else None
    return {
        "name": name.strip(),
        "email": normalized_email,
        "phone": normalized_phone,
    }
def search_student(students, keyword):
    """Retourne les étudiants dont le nom contient le mot-clé."""
    keyword = keyword.casefold()
    return [
        student
        for student in students
        if keyword in student["name"].casefold()
    ]
