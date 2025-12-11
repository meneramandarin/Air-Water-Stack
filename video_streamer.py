from livestreamer import Livestreamer
import os
# put limit in terms of how much is getting saved, so it's possible to let it run for several days


class video_streamer():										# class to use different streamers at the same time
	def __init__(self, link, filename):						# takes a link and a filename
		self.livestreamer = Livestreamer()					# calls livestreamer
		self.plugin = self.livestreamer.resolve_url(link)	# gives options from livestreamer, returns links, dif qualities etc
		self.streams = self.plugin.get_streams()			# return streams, plugin takes that data
		self.stream = self.streams['240p']					# picks stream at 360p resolution, or "best", or "low"
		self.fd = self.stream.open()						# opens the link
		self.link = link									# save link
		self.filename = filename							# save link
		try:
			os.remove(filename)								# deletes old file
			open(filename, 'ab').write('')					# writes empty file so if vid stream tries to get frame even if stream hasn't started yet
		except:
			open(filename, 'ab').write('')					# creates empty file again

	def streamBin(self):									# loop
		while True:
			try:
				self.data = self.fd.read(1024 * 1024)		# downloads 1 megabite

				open(self.filename, 'ab').write(self.data)	# opens file
			except Exception as ex:							# if it's not working prints exception
				print(ex)
				print('ex')
