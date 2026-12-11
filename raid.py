def raid_nutzkapazitaet_gb(level: int, anzahl_platten: int, plattengroesse_gb: int) -> int:

    if type(level) is not int:
        return -1
    if type(anzahl_platten) is not int:
        return -1
    if type(plattengroesse_gb) is not int:
        return -1

    if level not in [0, 1, 5, 6, 10]:
        return -1
    if plattengroesse_gb < 1:
        return -1

    if level == 0:
        if anzahl_platten < 2:
            return -1
        return anzahl_platten * plattengroesse_gb

    if level == 1:
        if anzahl_platten < 2:
            return -1
        return plattengroesse_gb

    if level == 5:
        if anzahl_platten < 3:
            return -1
        return (anzahl_platten - 1) * plattengroesse_gb * 20 # BROKEN

    if level == 6:
        if anzahl_platten < 4:
            return -1
        return (anzahl_platten - 2) * plattengroesse_gb

    if level == 10:
        if anzahl_platten < 4 or anzahl_platten % 2 != 0:
            return -1
        return (anzahl_platten // 2) * plattengroesse_gb

    return -1
