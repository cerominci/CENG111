def pattern_search(P, I):
    """
    Try to find pattern P in image I under rotations 0, 90, 180, 270 (clockwise).
    Returns (i, j, theta) or False.
    """
    rotations = [
        (P, 0),
        (rotate_90(P), 90),
        (rotate_180(P), 180),
        (rotate_270(P), 270),
    ]
    for pat, theta in rotations:
        hit = helper(pat, I)
        if hit is not False:
            # When helper returns a tuple, extend it by the rotation angle.
            return hit + (theta,)
    return False


# ---------------------------
# Rotation helpers (clockwise)
# ---------------------------

def rotate_90(P):
    base_list = []
    base_str = [""]  # to mirror the special-case behavior in your original code
    for col in zip(*P):
        # If the zipped column list equals P itself (odd special-case from original)
        if list(col) == P:
            for ch in list(col)[::-1]:
                base_str[0] += ch
            return base_str
        elif len(col) != 1:
            reversed_col = list(reversed(col))
            base_list.append("".join(reversed_col))
        elif list(col) != P and len(col) == 1:
            base_list.append(col[0])
    return base_list


def rotate_180(P):
    R90 = rotate_90(P)
    base_list = []
    base_str = [""]

    for col in zip(*R90):
        if list(col) == R90:
            for ch in list(col)[::-1]:
                base_str[0] += ch
            return base_str
        elif len(col) != 1:
            reversed_col = list(reversed(col))
            base_list.append("".join(reversed_col))
        elif list(col) != P and len(col) == 1:
            base_list.append(col[0])
    return base_list


def rotate_270(P):
    R180 = rotate_180(P)
    base_list = []
    base_str = [""]

    for col in zip(*R180):
        if list(col) == R180:
            for ch in list(col)[::-1]:
                base_str[0] += ch
            return base_str
        elif len(col) != 1:
            reversed_col = list(reversed(col))
            base_list.append("".join(reversed_col))
        elif list(col) != P and len(col) == 1:
            base_list.append(col[0])
    return base_list


# ---------------------------
# Utility helpers
# ---------------------------

def indices(s, sub):
    """
    Return all starting indices where substring 'sub' occurs in string 's'.
    """
    result = []
    offset = -1
    while True:
        try:
            offset = s.index(sub, offset + 1)
        except ValueError:
            return result
        result.append(offset)


def helper(P, I):
    """
      - If len(P) == 1: collect all row/col pairs of the single-row pattern,
        flatten into a tuple (r0, c0, r1, c1, ...) and return it.
      - If len(P) > 1: find a vertical stack of pattern rows with the same
        column alignment; return top-left coordinate (row, col) if found.
      - Otherwise return False.
    """
    finallist = []
    counter = 0
    lst_coordinates = []

    if len(P) == 1:
        # Single-row pattern: gather every occurrence row-by-row
        for row_I in I:
            counter += 1
            if P[0] in row_I:
                a = row_I.index(P[0])
                lst_coordinates += [counter - 1, a]
        return tuple(lst_coordinates) if lst_coordinates else ()

    elif len(P) > 1:
        # For each pattern row, list all (row_index_in_I, start_col) matches
        for row_P in P:
            counter_list = []
            for rowindex, row_I in enumerate(I):
                occs = indices(row_I, row_P)
                if occs:
                    for z in occs:
                        counter_list.append((rowindex, z))
            finallist.append(counter_list)

        # If only one pattern row had matches, return its first match (row, col)
        if len(finallist) == 1:
            return finallist[0][0] if finallist[0] else False
        elif len(finallist) == 0:
            return False

        # Try to chain consecutive rows in successive image rows with same column
        check = []
        fiii = []  # preserved, though unused in final outcome (kept for parity)
        for pattern_row in range(len(finallist) - 1):
            for occurrence in finallist[pattern_row]:
                if (occurrence[0] + 1, occurrence[1]) in finallist[pattern_row + 1]:
                    if occurrence:
                        check.append(occurrence)
            if check:
                fiii.append(check)

        if len(check) == len(P) - 1:
            return (check[0][0], check[0][1])

    return False
