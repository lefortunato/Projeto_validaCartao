import re

def identificar_bandeira(numero_cartao: str) -> str:
    # Remove espaços, traços e caracteres não numéricos
    numero = re.sub(r'\D', '', str(numero_cartao))
    
    if not numero:
        return "Número inválido"

    # Elo (Checar antes do Visa devido à sobreposição do dígito 4)
    prefixos_elo = (
        '4011', '4312', '4389', '4514', '4576', '5041', 
        '5067', '5090', '6277', '6362', '6363', '6504', '6516', '6550'
    )
    if any(numero.startswith(p) for p in prefixos_elo):
        return "Elo"

    # Visa
    if numero.startswith('4'):
        return "Visa"

    # MasterCard (51-55 ou 2221-2720)
    if len(numero) >= 2 and 51 <= int(numero[:2]) <= 55:
        return "MasterCard"
    if len(numero) >= 4 and 2221 <= int(numero[:4]) <= 2720:
        return "MasterCard"

    # American Express (34 ou 37)
    if numero.startswith(('34', '37')):
        return "American Express"

    # Discover (6011, 65, ou 644-649)
    if numero.startswith('6011') or numero.startswith('65'):
        return "Discover"
    if len(numero) >= 3 and 644 <= int(numero[:3]) <= 649:
        return "Discover"

    # Hipercard (6062)
    if numero.startswith('6062'):
        return "Hipercard"

    # Diners Club (300-305, 36, 38)
    if len(numero) >= 3 and 300 <= int(numero[:3]) <= 305:
        return "Diners Club"
    if numero.startswith(('36', '38')):
        return "Diners Club"

    # EnRoute (2014, 2149)
    if numero.startswith(('2014', '2149')):
        return "EnRoute"

    # JCB (3528 a 3589)
    if len(numero) >= 4 and 3528 <= int(numero[:4]) <= 3589:
        return "JCB"

    # Voyager (8699)
    if numero.startswith('8699'):
        return "Voyager"

    # Aura (geralmente começa com 50)
    if numero.startswith('50'):
        return "Aura"

    return "Bandeira não identificada ou desconhecida"