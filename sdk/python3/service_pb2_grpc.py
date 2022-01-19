"""Client and server classes corresponding to protobuf-defined services."""
import grpc
from google.protobuf import empty_pb2 as google_dot_protobuf_dot_empty__pb2
from . import service_pb2 as service__pb2

class SpotExchangeStub(object):
    """SpotExchange is a main service for assets exchange
    """

    def __init__(self, channel):
        """Constructor.

        Args:
            channel: A grpc.Channel.
        """
        self.ListOrders = channel.unary_stream('/gendocu.spot_exchange.SpotExchange/ListOrders', request_serializer=google_dot_protobuf_dot_empty__pb2.Empty.SerializeToString, response_deserializer=service__pb2.Order.FromString)
        self.PlaceOrder = channel.stream_stream('/gendocu.spot_exchange.SpotExchange/PlaceOrder', request_serializer=service__pb2.OrderRequest.SerializeToString, response_deserializer=service__pb2.Order.FromString)
        self.Balance = channel.unary_unary('/gendocu.spot_exchange.SpotExchange/Balance', request_serializer=service__pb2.BalanceRequest.SerializeToString, response_deserializer=service__pb2.BalanceResponse.FromString)

class SpotExchangeServicer(object):
    """SpotExchange is a main service for assets exchange
    """

    def ListOrders(self, request, context):
        """List all orders available on market.
        """
        context.set_code(grpc.StatusCode.UNIMPLEMENTED)
        context.set_details('Method not implemented!')
        raise NotImplementedError('Method not implemented!')

    def PlaceOrder(self, request_iterator, context):
        """Places the order on the spot exchange - the response stream returns all accepted by market orders.
        """
        context.set_code(grpc.StatusCode.UNIMPLEMENTED)
        context.set_details('Method not implemented!')
        raise NotImplementedError('Method not implemented!')

    def Balance(self, request, context):
        """Returns your account balance.
        """
        context.set_code(grpc.StatusCode.UNIMPLEMENTED)
        context.set_details('Method not implemented!')
        raise NotImplementedError('Method not implemented!')

def add_SpotExchangeServicer_to_server(servicer, server):
    rpc_method_handlers = {'ListOrders': grpc.unary_stream_rpc_method_handler(servicer.ListOrders, request_deserializer=google_dot_protobuf_dot_empty__pb2.Empty.FromString, response_serializer=service__pb2.Order.SerializeToString), 'PlaceOrder': grpc.stream_stream_rpc_method_handler(servicer.PlaceOrder, request_deserializer=service__pb2.OrderRequest.FromString, response_serializer=service__pb2.Order.SerializeToString), 'Balance': grpc.unary_unary_rpc_method_handler(servicer.Balance, request_deserializer=service__pb2.BalanceRequest.FromString, response_serializer=service__pb2.BalanceResponse.SerializeToString)}
    generic_handler = grpc.method_handlers_generic_handler('gendocu.spot_exchange.SpotExchange', rpc_method_handlers)
    server.add_generic_rpc_handlers((generic_handler,))

class SpotExchange(object):
    """SpotExchange is a main service for assets exchange
    """

    @staticmethod
    def ListOrders(request, target, options=(), channel_credentials=None, call_credentials=None, insecure=False, compression=None, wait_for_ready=None, timeout=None, metadata=None):
        return grpc.experimental.unary_stream(request, target, '/gendocu.spot_exchange.SpotExchange/ListOrders', google_dot_protobuf_dot_empty__pb2.Empty.SerializeToString, service__pb2.Order.FromString, options, channel_credentials, insecure, call_credentials, compression, wait_for_ready, timeout, metadata)

    @staticmethod
    def PlaceOrder(request_iterator, target, options=(), channel_credentials=None, call_credentials=None, insecure=False, compression=None, wait_for_ready=None, timeout=None, metadata=None):
        return grpc.experimental.stream_stream(request_iterator, target, '/gendocu.spot_exchange.SpotExchange/PlaceOrder', service__pb2.OrderRequest.SerializeToString, service__pb2.Order.FromString, options, channel_credentials, insecure, call_credentials, compression, wait_for_ready, timeout, metadata)

    @staticmethod
    def Balance(request, target, options=(), channel_credentials=None, call_credentials=None, insecure=False, compression=None, wait_for_ready=None, timeout=None, metadata=None):
        return grpc.experimental.unary_unary(request, target, '/gendocu.spot_exchange.SpotExchange/Balance', service__pb2.BalanceRequest.SerializeToString, service__pb2.BalanceResponse.FromString, options, channel_credentials, insecure, call_credentials, compression, wait_for_ready, timeout, metadata)