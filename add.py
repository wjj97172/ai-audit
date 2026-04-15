def add(a: int, b: int) -> int:
    """
    返回两个整数的和
    
    Args:
        a: 第一个整数
        b: 第二个整数
    
    Returns:
        两个整数的和
    """
    return a + b


if __name__ == "__main__":
    # 测试示例
    print(f"add(2, 3) = {add(2, 3)}")
    print(f"add(-1, 5) = {add(-1, 5)}")
    print(f"add(0, 0) = {add(0, 0)}")