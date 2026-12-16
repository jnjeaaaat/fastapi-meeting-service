## SQLAlchemy
- Python의 대표적인 ORM 라이브러리
- Python 객체와 데이터베이스 연결 -> SQL 없이도 CRUD 가능

## Pydantic
- Python의 type hint 적극 활용
- 주어진 데이터의 기대한 type, 누락 여부, 형식 검증

## SQLModel
- SQLAlchemy + Pydantic
- 예시
```python
# SQLAlchemy 모델 정의 예시
Base = declarative_base()

class User(Base):
    __tablename__ = 'users'

    id = Column(Integer, primary_key=True)
    username = Column(String(40))

# Pydantic 데이터 모델 정의 예시
class UserSchema(BaseModel):
    id: int
    username: str = Field(max_length=40)

# SQLModel 모델 정의 예시
class User(SQLModel, table=True):
    __tablename__ = "users"

    id: Optional[int] = Field(default=None, primary_key=True)
    username: str
```

## 모델 정의 기본 구성 요소
- \_\_tablename\_\_
  - SQLModel을 상속하고, table=True 인자 지정해야 유효
  - 테이블 이름 지정
  - 생략하면 class 이름 기반으로 정해짐
- primary key의 **default=None** 설정
  - pydantic으로 데이터 유효성을 검사할 때 id 를 제외하고 나머지를 검사하기 위함
- \_\_table_args\_\_ 의 UniqueConstraint
  - Field() 함수에 unique=True 설정을 안하고 싶을 때 따로 정의

## sa_column_kwargs
- SQLAlchemy Column 클래스에 사용할 인자 설정
- "server_default" 데이터베이스 영역에서 처리

## Relationship() 함수
- **back_populates**: 연관관계 에서의 역참조 설정
- **문자열 각주**: list[OAuthAccount] -> list["OAuthAccount"]
  - 자료형(클래스)를 지연 평가(lazy evaluation)
  - 순환참조 해결 or 아직 정의되지 않은 자료형을 참조할 때 사용
- **single_parent**: pydantic용 자료형 각주, 부모 객체 삭제 시 자식 객체도 삭제
- **uselist**: 기본값인 True 인 경우 자신을 향해 관계를 맺는 대상 여러개, False는 1:1

## JSONB
- PostgreSQL에서 JSON을 다루는 자료형 JSONB(JSON Binary)
- astext_type=Text()
  - JSONB 열의 값을 텍스트로 변환할 때 사용할 자료형 Text로 지정
  - 자료형 안정성 확보

## 자료형 유효성 검사 TYPE_CHECKING
- 실제 runtime 때는 주석처럼 무시 하다가, "Calendar" 처럼 자료형 검사할 때만 TYPE_CHECKING=True 후 import 진행
```python
    if TYPE_CHECKING:
        from appserver.apps.calendar.models import Calendar

        ... (생략)

    calendar: "Calendar" = Relationship( # 여기서 TYPE_CHECKING
        back_populates="host",
        sa_relationship_kwargs={"uselist": False, "single_parent": True},
    )
    oauth_accounts = list["OAuthAccount"] = Relationship(back_populates="user") # OAuthAccount는 같은 파일이라 안해도 됨
```