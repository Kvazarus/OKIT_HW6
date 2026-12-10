from ru.hse.IAuthorizationSource import IAuthorizationSource
from ru.hse.client.ApiClient import ApiClient
from ru.hse.client.Client import Client

# Public interface and its implementation can be called by consumers of the client.
IAuthorizationSource.ping
ApiClient.ping
# Public accessor for the manager, including its recorded operation errors.
Client.get_account_manager
