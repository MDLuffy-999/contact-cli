def create_category_filter(category):
    """Фильтр по категории (без учёта регистра)."""
    wanted = category.casefold()

    def category_filter(contacts):
        return [c for c in contacts if c["category"].casefold() == wanted]
    return category_filter
def create_name_search(query):
    """Поиск по части имени (без учёта регистра)."""
    needle = query.casefold()

    def name_search(contacts):
        return [c for c in contacts if needle in c["name"].casefold()]
    return name_search
def create_email_domain_filter(domain):
    """Фильтр по домену электронной почты."""
    wanted = domain.casefold().lstrip("@")

    def domain_filter(contacts):
        return [
            c for c in contacts
            if c["email"].casefold().rpartition("@")[2] == wanted
        ]
    return domain_filter
def create_pipeline(filters):
    """Объединить несколько фильтров в один."""
    steps = list(filters)
    def pipeline(contacts):
        result = list(contacts)
        for step in steps:
            result = step(result)
        return result
    return pipeline