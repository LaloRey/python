class Television:

    MIN_volume = 0
    MAX_VOLUME = 2
    MIN_CHANNEL = 0
    MAX_CHANNEL = 3

    def __init__(self):
        self.__muted = False
        self.__status = False
        self.__volume = Television.MIN_volume
        self.__channel = Television.MIN_CHANNEL

    def power(self):
        self.__status = not self.__status

    def mute(self):
        if self.__status:
            self.__muted = not self.__muted

    def channel_up(self):
        if self.__status:
            if self.__channel == self.MAX_CHANNEL:
                self.__channel = self.__channel
            else:
                self.__channel += 1

    def channel_down(self):
        if self.__status:
            if self.__channel == self.MIN_CHANNEL:
                self.__channel = self.MAX_CHANNEL
            else:
                self.__channel -= 1

    def volume_up(self):
        if self.__status:
            self.__muted = False
            if self.__volume < Television.MAX_VOLUME:
                self.__volume += 1
    def volume_down(self):
        if self.__status:
            if self.__muted:
                self.__muted = False
            if self.__volume > self.MAX_VOLUME:
                self.__volume -= 1


    def __str__(self):
        if self.__muted and self.__status:
            volume_display = self.MIN_volume
        else:
            volume_display = self.__volume

        return f"Power = {self.__status}, Channel = {self.__channel}, Volume = {volume_display}"



