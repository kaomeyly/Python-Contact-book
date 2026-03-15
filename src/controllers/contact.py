from fastapi import APIRouter, Body, Path, Query,File, HTTPException , UploadFile
from fastapi.responses import JSONResponse
from bson import ObjectId
from src.models.contact import StoreRequest, ContactResponse, contact_res
from src.services.contact import (
    insert_contact,
    find_contact,
    find_contacts,
    delete_contact,
    update_contact,
    paginate,
    update_contact_avatar,
)
from uuid import uuid4

contact_router = APIRouter()


@contact_router.post(
    '/api/contacts',
    summary='to create new contact',
    tags=['Contacts']
)
async def store(body: StoreRequest = Body()) -> ContactResponse:
    oid = insert_contact(body.name, body.phone, body.email, body.telegram, body.facebook)
    contact = find_contact(oid)
    return contact_res(contact)


@contact_router.delete(
    '/api/contacts/{id}',
    summary='to delete contact by id',
    tags=['Contacts']
)
async def destroy(id: str = Path(..., max_length=50, example='6972eb9a96cd101716e2d8e3')):
    oid = ObjectId(id)
    contact = find_contact(oid)
    if contact is None:
        raise HTTPException(422, 'Contact not found')
    delete_contact(oid)
    return JSONResponse(None)


@contact_router.put(
    '/api/contacts/{id}',
    summary='to update contact by id',
    tags=['Contacts']
)
async def update(
    id: str = Path(..., max_length=50, example='6972eb9a96cd101716e2d8e3'),
    body: StoreRequest = Body()
) -> ContactResponse:
    oid = ObjectId(id)
    contact = find_contact(oid)
    if contact is None:
        raise HTTPException(422, 'Contact not found')
    update_contact(oid, body.name, body.phone, body.email, body.telegram, body.facebook)
    contact = find_contact(oid)
    return contact_res(contact)


# @contact_router.get(
#     '/api/contacts',
#     summary='to get all contacts',
#     tags=['Contacts']
# )
# async def index(
#     page: int = Query(1, ge=1),
#     size: int = Query(5, ge=1)
# ) -> list[ContactResponse]:
#     contacts = find_contacts(page, size)
#     # items = [contact_res(contact) for contact in contacts] # list comprehension
#     items = []
#     for contact in contacts:
#         items.append(contact_res(contact))
#     return items



@contact_router.get(
    '/api/contacts',
    summary='to get all contacts',
    tags=['Contacts'],
    
)
async def index(
    page: int = Query(1, ge=1),
    size: int = Query(5, ge=1),
    search: str = Query('', max_length=20)
):
    # get records
    contacts = find_contacts(page, size)
    items = []
    
    for contact in contacts:
        items.append(contact_res(contact))
    # find total and page
    total, pages = paginate(size)
    return {'rows': items, 'total': total, 'pages': pages, 'current': page, 'size': size}



@contact_router.get(
    '/api/contacts/{id}',
    summary='to get contact by id',
    tags=['Contacts']
)
async def find(id: str = Path(..., max_length=50, example='6972eb9a96cd101716e2d8e3')) -> ContactResponse:
    oid = ObjectId(id)
    contact = find_contact(oid)
    if contact is None:
        raise HTTPException(422, 'Contact not found')
    return contact_res(contact)


@contact_router.post('/api/contacts-avatar{id}',summary='to update contact avatar by id',tags=["Contacts"])

async def update_avatar(
    id: str = Path(..., max_length=50),
    avatar:UploadFile = File(...)
):
    
    oid = ObjectId(id)
    contact = find_contact(oid)
    if contact is None:
        raise HTTPException(422, 'Contact not found')

    extension = avatar.filename[-4:]
    if extension not in ['.png','.jpg']:
        raise HTTPException(422, 'Merl type file pg')

    if avatar.size >1_048_576:
        raise HTTPException(422,'filt thom mes bruh')

    #upload to cloudinry
    

    return 'ok'



    
