from ru.hse.Account import Account
from ru.hse.IAccountDataSource import IAccountDataSource
from ru.hse.IAuthorizationSource import IAuthorizationSource
from ru.hse.OperationException import OperationException
from ru.hse.OperationResponse import OperationResponse as Response
from ru.hse.client.AccountManager import AccountManager
from ru.hse.client.ApiClient import ApiClient


class Client:
    def __init__(
        self,
        auth_source: IAuthorizationSource | str | None,
        data_source: IAccountDataSource | None,
    ):
        if isinstance(auth_source, str):
            if data_source is not None:
                raise ValueError("A server URL supplies both data sources")
            api = ApiClient(auth_source)
            self.account_manager = AccountManager(api, api)
        else:
            self.account_manager = AccountManager(auth_source, data_source)

    def get_account_manager(self) -> AccountManager:
        return self.account_manager

    def register(self, login: str | None, password: str | None) -> Account | None:
        size = len(self.account_manager.get_exceptions())
        account = self.account_manager.register(login, password)
        if account is None:
            self._raise_known_errors(
                size,
                (
                    Response.NULL_ARGUMENT,
                    Response.ALREADY_INITIATED,
                    Response.UNDEFINED_ERROR,
                    Response.CONNECTION_ERROR,
                ),
            )
        return account

    def login(self, login: str | None, password: str | None) -> Account | None:
        size = len(self.account_manager.get_exceptions())
        account = self.account_manager.login(login, password)
        if account is None:
            self._raise_known_errors(
                size,
                (
                    Response.NULL_ARGUMENT,
                    Response.UNDEFINED_ERROR,
                    Response.CONNECTION_ERROR,
                    Response.ALREADY_LOGGED,
                    Response.NO_USER_INCORRECT_PASSWORD,
                ),
            )
        return account

    def logout(self, account: Account | None) -> bool:
        size = len(self.account_manager.get_exceptions())
        result = self.account_manager.logout(account)
        if not result:
            self._raise_known_errors(
                size,
                (
                    Response.UNDEFINED_ERROR,
                    Response.NULL_ARGUMENT,
                    Response.NOT_LOGGED,
                    Response.INCORRECT_SESSION,
                    Response.CONNECTION_ERROR,
                ),
            )
        return result

    def _raise_known_errors(self, start: int, error_codes: tuple[int, ...]) -> None:
        for error in self.account_manager.get_exceptions()[start:]:
            if error.response.code in error_codes:
                raise error
            print(error)

    @staticmethod
    def get_balance(account: Account) -> float:
        return Client._read_amount(account.get_balance())

    @staticmethod
    def withdraw(account: Account, amount: float) -> float:
        return Client._read_amount(account.withdraw(amount))

    @staticmethod
    def deposit(account: Account, amount: float) -> float:
        return Client._read_amount(account.deposit(amount))

    @staticmethod
    def _read_amount(response: Response) -> float:
        if response.code == Response.SUCCEED:
            return response.body
        if response.code != Response.INCORRECT_RESPONSE:
            raise OperationException(response)
        print(response)
        return float("nan")
