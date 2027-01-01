CC       = gcc
CFLAGS   = -Os -Wall -Wextra
CPPFLAGS = -DLOG_USE_COLOR
LDLIBS   = -lev

BINDIR   = bin
TARGET   = $(BINDIR)/server
SOURCES  = server.c http_parser.c hashmap.c http_request.c log.c

all: $(TARGET)

$(TARGET): $(SOURCES)
	@mkdir -p $(BINDIR)
	$(CC) $(CPPFLAGS) $(CFLAGS) -o $@ $(SOURCES) $(LDLIBS)

clean:
	rm -rf $(BINDIR)

.PHONY: all clean
