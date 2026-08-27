from sqlalchemy import select
from sqlalchemy.orm import Session

from models.urlpointer import UrlPointer


class UrlPointerRepository:

    def __init__(self, session: Session):
        self.session = session

    def create(self, url_pointer: UrlPointer) -> UrlPointer:
        self.session.add(url_pointer)
        self.session.commit()
        self.session.refresh(url_pointer)

        return url_pointer

    def find_by_short_path(self, short_path: str) -> UrlPointer | None:
        stmt = select(UrlPointer).where(
            UrlPointer.short_path == short_path
        )

        return self.session.scalar(stmt)

    def find_all(self) -> list[UrlPointer]:
        stmt = select(UrlPointer)

        return list(self.session.scalars(stmt).all())

    def delete(self, url_pointer: UrlPointer) -> None:
        self.session.delete(url_pointer)
        self.session.commit()
