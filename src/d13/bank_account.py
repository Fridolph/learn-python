class BankAccount:
    """银行账户类"""

    # 类属性
    interest_rate = 0.03 # 年利率

    def __init__(self, account_holder, balance = 0):
        """初始化银行账户\n
        :param account_holder: 账户持有人姓名
        :param balance: 初始余额，默认为0
        """
        self.account_holder = account_holder
        self._balance = balance # 私有属性
        self.transaction_history = []

    @property
    def balance(self):
        """获取当前余额"""
        return self._balance

    def deposit(self, amount):
        """存款"""
        if amount <= 0:
            raise ValueError("存款金额必须为正数")
        self._balance += amount
        self.transaction_history.append(f"存款 +${amount}")
        return self._balance

    def withdraw(self, amount):
        """取款"""
        if amount <= 0:
            raise ValueError("取款金额必须为正数")
        if amount > self._balance:
            raise ValueError("当前余额不足")
        self._balance -= amount
        self.transaction_history.append(f"取款: -{amount}")
        return self._balance

    def apply_interest(self):
        """应用年利息"""
        interest = self._balance * BankAccount.interest_rate
        self._balance += interest
        self.transaction_history.append(f"利息: +{interest:.2f}")
        return interest

    def get_statement(self):
        """获取账户信息"""
        # statement = f"账户持有人: {self.account_holder}\n"
        # statement += f"当前余额: {self._balance:.2f}\n"
        # statement += "交易记录: \n"
        # statement += "\n".join(self.transaction_history[-5:]) # 显示最近5条记录

        # 另一种字符串的写法
        recent_records = "\n".join(self.transaction_history[-5:])

        statement = f"""账户持有人: {self.account_holder}
当前余额: {self._balance:.2f}
交易记录: {recent_records}"""
        return statement

# 使用示例
account = BankAccount("张三", 10000)
account.deposit(500)
account.withdraw(200)
account.apply_interest()
print(account.get_statement())