def validar_usuario(nome, email, senha):

    if not nome.strip():
        return "Informe seu nome."

    if not email.strip():
        return "Informe seu e-mail."

    if "@" not in email or " " in email:
        return "Informe um e-mail válido."

    if not senha.strip():
        return "Informe sua senha."

    if len(senha) < 8:
        return "A senha deve ter pelo menos 8 caracteres."

    return None

