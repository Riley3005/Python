class Television:
  def __init__(self):
    self.MIN_VOLUME = 0
    self.MAX_VOLUME = 100
    self.MIN_CHANNEL = 0
    self.MAX_CHANNEL = 3

    self._status = False
    self._muted = False
    self._volume = self.MIN_VOLUME
    self._channel = self.MIN_CHANNEL

  def power(self):
    self._status = not self._status
    return self._status

  def mute(self):
    self._muted = not self._muted
    return self._muted

  def channel_up(self):
    if self._channel == self.MAX_CHANNEL + 1 and self._status == True:
      self._channel = self.MIN_CHANNEL 

    self._channel += 1
    if self._status == False:
      self._channel -= 1

  def channel_down(self):
    if self._channel == self.MIN_CHANNEL - 1 and self._status == True:
      self._channel = self.MAX_CHANNEL 

    self._channel -= 1
    if self._status == False:
      self._channel += 1

  def volume_up(self):
    self._volume += 1
    if self._volume >= self.MAX_VOLUME and self._status == True:
      self._volume = self.MAX_VOLUME

    if self._status == False:
      self._volume -= 1

  def volume_down(self):
    self._volume -= 1
    if self._volume <= self.MIN_VOLUME and self._status == True:
      self._volume = self.MIN_VOLUME

    if self._status == False:
      self._volume += 1

  def __str__(self):
    return f"Power = {self._status}, Channel = {self._channel}, Volume = {self._volume}"

