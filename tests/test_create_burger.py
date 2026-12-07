from praktikum.burger import Burger
from praktikum.bun import Bun
from unittest.mock import Mock
from praktikum.ingredient_types import INGREDIENT_TYPE_FILLING, INGREDIENT_TYPE_SAUCE
from praktikum.database import Database
from praktikum.ingredient import Ingredient
import pytest


class TestBurger:

    #Добавление булок
    def test_set_buns(self):

        burger = Burger()
        bun = Bun('ТестБулка', 123.0)

        burger.set_buns(bun)

        assert burger.bun == bun
    #Мок для добавления ингредиентов
    def make_ingredient(name, price, ingredient_type):
        mock = Mock()
        mock.get_name.return_value = name
        mock.get_price.return_value = price
        mock.get_type = ingredient_type
        return mock
    
    #Тест добавления ингредиентов разных типов
    @pytest.mark.parametrize('ingredient',[make_ingredient('Соус фирменный', '231.2', INGREDIENT_TYPE_SAUCE),
    make_ingredient('Котлета', '100', INGREDIENT_TYPE_FILLING),])
    def test_add_ingredients(self,ingredient):
    
        burger = Burger()
        burger.add_ingredient(ingredient)
        assert burger.ingredients[0] == ingredient

    #Тест удаления ингредиента
    def test_remove_ingridients(self):
    
        burger = Burger()
        mock_ingredient = Mock()

        burger.add_ingredient(mock_ingredient)
        burger.remove_ingredient(0)

        assert len(burger.ingredients) == 0


    #Тест перемещения ингредиентов
    def test_move_ingredients(self):

         burger = Burger()
         mock_ingredient_1 = Mock()
         mock_ingredient_2 = Mock()

         burger.add_ingredient(mock_ingredient_1)
         burger.add_ingredient(mock_ingredient_2)
         burger.move_ingredient(0,1)

         assert burger.ingredients[0] == mock_ingredient_2

    #Тест получения цены
    def test_get_price(self):

        burger = Burger()
        database = Database()

        bun = database.available_buns()[0]
        sauce = database.available_ingredients()[0]
        filling = database.available_ingredients()[3]
        expected_price = bun.get_price() * 2 + sauce.get_price() + filling.get_price()

        burger.set_buns(bun)
        burger.add_ingredient(sauce)
        burger.add_ingredient(filling)

        assert burger.get_price() == expected_price

    #Тест получение чека
    def test_get_receipt(self):

        burger = Burger()
        database = Database()

        burger.set_buns(database.available_buns()[0])
        burger.add_ingredient(database.available_ingredients()[0])
        burger.add_ingredient(database.available_ingredients()[3])

        expected_receipt = ('(==== black bun ====)\n'
                            '= sauce hot sauce =\n'
                            '= filling cutlet =\n'
                            '(==== black bun ====)\n'
                            '\nPrice: 400')
        
        assert expected_receipt == burger.get_receipt()

  