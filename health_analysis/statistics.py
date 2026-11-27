def calculate_statistics(values):
    """
    Beräknar statistiska mått för en given dataserie.

    Tar emot en Pandas Series och returnerar:
    - medelvärde
    - median
    - antal giltiga observationer
    - standardavvikelse
    """
    mean = values.mean()
    median = values.median()
    count = values.count()
    std = values.std()
    return mean, median, count, std
