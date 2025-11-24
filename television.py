class Television:
    """
    simple television remote that can be turned on and off.
    it can also be muted and have volume adjusted.
    it can also change channels."""

    #class variables ( constants )
    MIN_VOLUME = 0
    MAX_VOLUME = 2
    MIN_CHANNEL = 0
    MAX_CHANNEL = 3

    def __init__(self) -> None:

        """
        Initialize the television with default values.
        satus = False
         volume = MIN_volume
         channel = MIN_CHANNEL
         muted = False"""

        self.__muted = False
        self.__status = False
        self.__volume = Television.MIN_VOLUME
        self.__channel = Television.MIN_CHANNEL

    def power(self) -> None:
        """
        Toggle the power on and off.
        if off --> turn on.
        if on --> turn off.
        """
        self.__status = not self.__status

    def mute(self) -> None:
        """
        Toggle the mute state, but only when the television is on.

        When off does nothing.
        """
        if self.__status:
            self.__muted = not self.__muted

    def channel_up(self) -> None:
        """
        Increase the channel by 1, but only when the television is on.
         When the channel is at the maximum, set it back to the minimum.
         when off does nothing.
         """
        if self.__status:
            if self.__channel == self.MAX_CHANNEL:
                self.__channel = self.MIN_CHANNEL
            else:
                self.__channel += 1

    def channel_down(self) -> None:
        """
         Decrease the channel by 1, but only when the television is on.
         When the channel is at the minimum, set it back to the maximum.
         when off does nothing.
         """
        if self.__status:
            if self.__channel == self.MIN_CHANNEL:
                self.__channel = self.MAX_CHANNEL
            else:
                self.__channel -= 1

    def volume_up(self) -> None:
        """
        Increase the volume by 1, but only when the television is on.
        if MUted --> set muted to False.
        if volume is at the maximum it stays at max(no wraping)
        when off does nothing.
         """
        if self.__status:
            self.__muted = False
            if self.__volume < Television.MAX_VOLUME:
                self.__volume += 1

    def volume_down(self) -> None:
        """
        Decrease the volume by 1, but only when the television is on.
        if Muted --> set muted to False.
        if volume is at the minimum it stays at min(no wraping)
        when off does nothing.
        """
        if self.__status:
            if self.__muted:
                self.__muted = False
            if self.__volume > self.MIN_VOLUME:
                self.__volume -= 1

    def __str__(self) -> str:
        """
        Returns : "power = [status], channel = [channel], volume = [volume]"

        if TV is ON and muted --> displays volume = 0
        else displays volume = actual volume.
        """
        if self.__muted and self.__status:
            volume_display = self.MIN_VOLUME
        else:
            volume_display = self.__volume

        return f"Power = {self.__status}, Channel = {self.__channel}, Volume = {volume_display}"



