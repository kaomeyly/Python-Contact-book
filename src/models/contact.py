from pydantic import BaseModel, Field, EmailStr, HttpUrl

class StoreRequest(BaseModel):
    name: str = Field(..., max_length=255, examples=['Winner'])
    phone: str = Field(..., max_length=15, examples=['0123456789'])
    email: EmailStr | None = Field(None, examples=['winner@gmail.com'])
    telegram: HttpUrl | None = Field(None, examples=['https://t.me/@winner'])
    facebook: HttpUrl | None = Field(None, examples=['https://facebook.com/@winner'])

class ContactResponse(BaseModel):
    id: str
    name: str
    avatar: str | None
    phone: str
    email: str | None
    telegram: str | None
    facebook: str | None

def contact_res(contact: dict):
    return ContactResponse(
        id=str(contact['_id']),
        name=contact['name'],
        avatar=contact['avatar'],
        phone=contact['phone'],
        email=contact['email'],
        telegram=contact['telegram'],
        facebook=contact['facebook']
    )