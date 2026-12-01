def math_story(name: str, x: int, y: int) -> str:
    """
    학생들이 각자 재미있는 수학 스토리를 만드는 함수.
    """
    total = x + y

    return (
        f"{name}은 숫자 {x}와 숫자 {y}를 모았다. "
        f"합계는 {total}이 되었다!"
    )