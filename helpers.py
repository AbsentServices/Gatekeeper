async def send_ephemeral(ctx, content=None, **kwargs):
    """Send a reply only the author can see when the command is a slash command.

    Prefix commands cannot make ephemeral replies, so they get a normal reply.
    """
    if ctx.interaction is not None:
        return await ctx.send(content, ephemeral=True, **kwargs)
    return await ctx.send(content, **kwargs)
