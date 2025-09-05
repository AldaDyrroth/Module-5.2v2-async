from pydantic import BaseModel
from faker import Faker

faker = Faker()

class UserCreds(BaseModel):
    first_name: str
    last_name: str
    postcode: str


class Generators:

    @staticmethod
    def rcpn_data() -> UserCreds:
        return UserCreds(
            first_name=faker.first_name(),
            last_name=faker.last_name(),
            postcode=faker.postcode()
        )

    @staticmethod
    def fail_rcpn_data() -> UserCreds:
        return UserCreds(
            first_name=faker.first_name(),
            last_name=faker.last_name(),
            postcode=faker.last_name()
        )
    @staticmethod
    def empty_rcpn_data() -> UserCreds:
        return UserCreds(
            first_name=faker.first_name(),
            last_name=faker.last_name(),
            postcode=""
        )
