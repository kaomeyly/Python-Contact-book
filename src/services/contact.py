from src.config.mongo import collections
import math


def insert_contact(name, phone, email, telegram, facebook):
    result = collections('contacts').insert_one({
        'avatar': None,
        'name': name,
        'phone': phone,
        'email': email,
        'telegram': str(telegram),
        'facebook': str(facebook)
    })
    return result.inserted_id


def find_contact(oid):
    return collections('contacts').find_one({'_id': oid})


def find_contacts(page, size , search):
    skip = size * (page - 1)
    # search = 'nic'
    return collections('contacts').find({
        'name':{'$regex':search,'$options':'i'}}).sort({'name': 1}).skip(skip).limit(size).to_list()

def paginate(size):
    total = collections('contacts').count_documents({})
    pages = math.ceil(total / size)
    return total, pages


def delete_contact(oid):
    collections('contacts').delete_one({'_id': oid})


def update_contact(oid, name, phone, email, telegram, facebook):
    collections('contacts').update_one(
        {'_id': oid},
        {
            '$set': {
                'name': name,
                'phone': phone,
                'email': email,
                'telegram': str(telegram),
                'facebook': str(facebook)
            }
        }
    )

def update_contact_avatar(filename,oid):
    collections('contacts').update_one(
        {'_id': oid},
        {
            '$set': {
                'avatar': filename
            }
        }
    )


