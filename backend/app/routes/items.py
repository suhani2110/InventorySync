from flask_restx import Namespace, Resource, fields
from flask import request, jsonify
from ..models import Item
from ..auth import jwt_required

ns = Namespace('items')

item_model = ns.model('Item', {
    'name': fields.String(required=True),
    'sku': fields.String(required=True),
    'quantity': fields.Integer(required=True),
    'min_stock': fields.Integer(required=True),
    'location': fields.String(),
    'notes': fields.String(),
})

@ns.route('')
class ItemList(Resource):
    @jwt_required()
    def get(self):
        q = {}
        if request.args.get('low_stock') == '1':
            q['$expr'] = {'$lt': ['$quantity', '$min_stock']}
        items = Item.list_items(q)
        # convert ObjectId -> str
        from bson import ObjectId
        for it in items:
            it['_id'] = str(it['_id'])
        return items

    @ns.expect(item_model)
    @jwt_required(roles=['admin'])
    def post(self):
        data = request.json
        created = Item.create_item(data)
        return created, 201

@ns.route('/<string:item_id>')
class ItemResource(Resource):
    @jwt_required()
    def get(self, item_id):
        it = Item.get_item(item_id)
        if not it: return {'message':'Not found'}, 404
        it['_id'] = str(it['_id'])
        return it

    @ns.expect(item_model)
    @jwt_required(roles=['admin'])
    def put(self, item_id):
        data = request.json
        updated = Item.update_item(item_id, data)
        if updated:
            updated['_id'] = str(updated['_id'])
            return updated
        return {'message':'Not found'}, 404

    @jwt_required(roles=['admin'])
    def delete(self, item_id):
        Item.delete_item(item_id)
        return {'message':'deleted'}
