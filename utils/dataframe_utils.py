"""
데이터프레임 유틸리티 함수들
"""

import pandas as pd


def count_normal_values_per_row(df):
    """
    데이터프레임의 각 행에서 "정상" 값의 개수를 세어 리스트로 반환

    Parameters:
    -----------
    df : pandas.DataFrame
        분석할 데이터프레임

    Returns:
    --------
    list
        각 행의 "정상" 값 개수를 담은 리스트

    Examples:
    ---------
    >>> import pandas as pd
    >>> df = pd.DataFrame({
    ...     'A': ['정상', '비정상', '정상'],
    ...     'B': ['정상', '정상', '비정상'],
    ...     'C': ['정상', '정상', '정상']
    ... })
    >>> count_normal_values_per_row(df)
    [3, 2, 2]
    """
    # 각 행에서 "정상" 값의 개수를 세기
    normal_counts = (df == "정상").sum(axis=1).tolist()
    return normal_counts


def count_normal_values_per_row_with_index(df):
    """
    데이터프레임의 각 행에서 "정상" 값의 개수를 세어 딕셔너리로 반환
    (행 인덱스를 포함)

    Parameters:
    -----------
    df : pandas.DataFrame
        분석할 데이터프레임

    Returns:
    --------
    dict
        {행_인덱스: "정상"_개수} 형태의 딕셔너리

    Examples:
    ---------
    >>> import pandas as pd
    >>> df = pd.DataFrame({
    ...     'A': ['정상', '비정상', '정상'],
    ...     'B': ['정상', '정상', '비정상'],
    ...     'C': ['정상', '정상', '정상']
    ... })
    >>> count_normal_values_per_row_with_index(df)
    {0: 3, 1: 2, 2: 2}
    """
    # 각 행에서 "정상" 값의 개수를 세기
    normal_counts = (df == "정상").sum(axis=1).to_dict()
    return normal_counts


def add_normal_count_column(df, column_name='정상_개수'):
    """
    데이터프레임에 각 행의 "정상" 값 개수를 담은 새로운 컬럼 추가

    Parameters:
    -----------
    df : pandas.DataFrame
        분석할 데이터프레임
    column_name : str, optional
        추가할 컬럼의 이름 (기본값: '정상_개수')

    Returns:
    --------
    pandas.DataFrame
        "정상" 개수 컬럼이 추가된 데이터프레임

    Examples:
    ---------
    >>> import pandas as pd
    >>> df = pd.DataFrame({
    ...     'A': ['정상', '비정상', '정상'],
    ...     'B': ['정상', '정상', '비정상'],
    ...     'C': ['정상', '정상', '정상']
    ... })
    >>> result_df = add_normal_count_column(df)
    >>> print(result_df)
         A    B    C  정상_개수
    0  정상   정상   정상      3
    1  비정상  정상   정상      2
    2  정상   비정상  정상      2
    """
    df_copy = df.copy()
    df_copy[column_name] = (df == "정상").sum(axis=1)
    return df_copy


# 사용 예제
if __name__ == "__main__":
    # 샘플 데이터프레임 생성
    sample_df = pd.DataFrame({
        '검사항목1': ['정상', '비정상', '정상', '정상', '비정상'],
        '검사항목2': ['정상', '정상', '비정상', '정상', '정상'],
        '검사항목3': ['정상', '정상', '정상', '정상', '정상'],
        '검사항목4': ['비정상', '정상', '정상', '비정상', '정상'],
        '검사항목5': ['정상', '비정상', '정상', '정상', '정상']
    })

    print("원본 데이터프레임:")
    print(sample_df)
    print("\n" + "="*50 + "\n")

    # 방법 1: 리스트로 반환
    normal_counts_list = count_normal_values_per_row(sample_df)
    print("각 행의 '정상' 값 개수 (리스트):")
    print(normal_counts_list)
    print("\n" + "="*50 + "\n")

    # 방법 2: 딕셔너리로 반환 (인덱스 포함)
    normal_counts_dict = count_normal_values_per_row_with_index(sample_df)
    print("각 행의 '정상' 값 개수 (딕셔너리):")
    print(normal_counts_dict)
    print("\n" + "="*50 + "\n")

    # 방법 3: 데이터프레임에 컬럼 추가
    df_with_counts = add_normal_count_column(sample_df)
    print("'정상_개수' 컬럼이 추가된 데이터프레임:")
    print(df_with_counts)
